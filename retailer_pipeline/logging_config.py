"""Centralized logging configuration."""

import logging


def configure_logging(level: int = logging.INFO) -> None:
    """Configure root logger with a consistent timestamped format.

    Idempotent: safe to call multiple times. Subsequent calls are no-ops
    because ``basicConfig`` only runs if no handlers are attached.
    """
    logging.basicConfig(
        level=level,
        format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
    )
