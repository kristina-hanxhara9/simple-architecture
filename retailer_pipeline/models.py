"""Pydantic v2 data models for the retailer research pipeline."""

from typing import Literal, Optional

from pydantic import BaseModel, Field


class RetailerProfile(BaseModel):
    """Structured output produced by the enrichment + classification stages.

    Only ``retailer_name`` and ``confidence_score`` are required so that an
    agent failing partway through still returns a usable record.
    """

    retailer_name: str = Field(
        description="Name of the retailer as provided in the input."
    )
    input_address: Optional[str] = Field(
        default=None,
        description="Full address from the input Excel so it travels through the pipeline.",
    )
    verified_website: Optional[str] = Field(
        default=None,
        description="Official website URL confirmed via web research.",
    )
    phone_number: Optional[str] = Field(
        default=None,
        description="Primary phone number found on the website or directory.",
    )
    email_address: Optional[str] = Field(
        default=None,
        description="Primary contact email found on the website.",
    )
    is_chain: Optional[bool] = Field(
        default=None,
        description="True if the retailer operates more than one trading location.",
    )
    number_of_locations: Optional[int] = Field(
        default=None,
        description="Approximate number of sites found from web research.",
    )
    is_buying_group_member: Optional[bool] = Field(
        default=None,
        description="True if the retailer belongs to a buying group or symbol group.",
    )
    buying_group_name: Optional[str] = Field(
        default=None,
        description="Name of the buying group or symbol group if found.",
    )
    primary_product_categories: Optional[list[str]] = Field(
        default=None,
        description="Main product categories sold by the retailer.",
    )
    brands_stocked: Optional[list[str]] = Field(
        default=None,
        description="Actual brand names found on the website or from web search.",
    )
    price_positioning: Optional[Literal["budget", "mid-market", "premium", "luxury"]] = Field(
        default=None,
        description="Overall price positioning of the retailer.",
    )
    price_range_examples: Optional[list[str]] = Field(
        default=None,
        description=(
            "Concrete price examples found on the site, e.g. "
            "'dog food from £1.50 per pouch' or 'power tools £15 to £400'."
        ),
    )
    about_summary: Optional[str] = Field(
        default=None,
        description="Two to three sentence summary of the retailer.",
    )
    year_founded: Optional[str] = Field(
        default=None,
        description="Year the retailer was founded if found.",
    )
    number_of_employees: Optional[str] = Field(
        default=None,
        description="Approximate number of employees if found.",
    )
    channel_assigned: Optional[str] = Field(
        default=None,
        description="Channel name assigned by the classification agent.",
    )
    channel_confidence: Optional[float] = Field(
        default=None,
        ge=0.0,
        le=1.0,
        description="Classification confidence between 0.0 and 1.0.",
    )
    channel_reasoning: Optional[str] = Field(
        default=None,
        description="Two to four sentence explanation of the channel assignment.",
    )
    runner_up_channels: Optional[list[str]] = Field(
        default=None,
        description="Other plausible channels considered during classification.",
    )
    flagged_for_review: bool = Field(
        default=False,
        description="True when confidence is low or an error occurred.",
    )
    confidence_score: float = Field(
        ge=0.0,
        le=1.0,
        description="Overall enrichment confidence between 0.0 and 1.0.",
    )
    enrichment_error: Optional[str] = Field(
        default=None,
        description="Error message if enrichment failed.",
    )
    classification_error: Optional[str] = Field(
        default=None,
        description="Error message if classification failed.",
    )
