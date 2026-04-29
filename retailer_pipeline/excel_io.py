"""Excel input and output helpers.

Isolates all openpyxl interaction so the pipeline stays focused on
orchestration. The output workbook always has three sheets:
    1. Enriched and Classified — every row processed
    2. Flagged for Review      — rows with ``flagged_for_review=True``
    3. Run Log                  — run-level summary statistics
"""

from datetime import datetime
from typing import Any

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

from .models import RetailerProfile

PROFILE_FIELDS: list[str] = list(RetailerProfile.model_fields.keys())


def load_input_retailers(input_filepath: str) -> list[tuple[str, str]]:
    """Read the input Excel and return ``[(name, address), ...]`` from its active sheet.

    Assumes row 1 is headers, column A is name, column B is address.
    Rows with an empty name in column A are skipped.
    """
    wb = load_workbook(input_filepath, read_only=True, data_only=True)
    try:
        ws = wb.active
        retailers: list[tuple[str, str]] = []
        for row in ws.iter_rows(min_row=2, max_col=2, values_only=True):
            name = row[0]
            if not name:
                continue
            address = row[1] if len(row) > 1 and row[1] else ""
            retailers.append((str(name).strip(), str(address).strip()))
        return retailers
    finally:
        wb.close()


def _field_to_cell(value: Any) -> Any:
    if value is None:
        return ""
    if isinstance(value, list):
        return ", ".join(str(v) for v in value)
    if isinstance(value, bool):
        return "Yes" if value else "No"
    return value


def _write_profile_sheet(ws, profiles: list[RetailerProfile]) -> None:
    header_font = Font(bold=True)
    for col_idx, name in enumerate(PROFILE_FIELDS, start=1):
        cell = ws.cell(row=1, column=col_idx, value=name)
        cell.font = header_font
        ws.column_dimensions[cell.column_letter].width = len(name) + 4
    for row_idx, profile in enumerate(profiles, start=2):
        data = profile.model_dump()
        for col_idx, field_name in enumerate(PROFILE_FIELDS, start=1):
            ws.cell(row=row_idx, column=col_idx, value=_field_to_cell(data[field_name]))


def _write_run_log(
    ws,
    *,
    input_path: str,
    profiles: list[RetailerProfile],
    run_start: datetime,
) -> None:
    header_font = Font(bold=True)
    total = len(profiles)
    enriched_ok = sum(1 for p in profiles if p.confidence_score > 0.6)
    flagged = sum(1 for p in profiles if p.flagged_for_review)
    enrich_errors = sum(1 for p in profiles if p.enrichment_error)
    class_errors = sum(1 for p in profiles if p.classification_error)
    avg_conf = (
        sum(p.confidence_score for p in profiles) / total if total else 0.0
    )

    rows = [
        ("Run timestamp (ISO)", run_start.isoformat()),
        ("Input file", input_path),
        ("Total retailers processed", total),
        ("Successfully enriched (confidence > 0.6)", enriched_ok),
        ("Flagged for review", flagged),
        ("Enrichment errors", enrich_errors),
        ("Classification errors", class_errors),
        ("Average confidence score", round(avg_conf, 4)),
    ]
    for row_idx, (label, value) in enumerate(rows, start=1):
        cell_a = ws.cell(row=row_idx, column=1, value=label)
        cell_a.font = header_font
        ws.cell(row=row_idx, column=2, value=value)
    ws.column_dimensions["A"].width = 42
    ws.column_dimensions["B"].width = 50


def write_output_workbook(
    output_filepath: str,
    *,
    profiles: list[RetailerProfile],
    input_filepath: str,
    run_start: datetime,
) -> None:
    """Build and save the three-sheet output workbook."""
    wb = Workbook()

    ws_all = wb.active
    ws_all.title = "Enriched and Classified"
    _write_profile_sheet(ws_all, profiles)

    flagged = [p for p in profiles if p.flagged_for_review]
    ws_flagged = wb.create_sheet("Flagged for Review")
    _write_profile_sheet(ws_flagged, flagged)

    ws_log = wb.create_sheet("Run Log")
    _write_run_log(
        ws_log,
        input_path=input_filepath,
        profiles=profiles,
        run_start=run_start,
    )

    wb.save(output_filepath)
