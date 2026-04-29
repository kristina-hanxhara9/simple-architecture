"""Retailer desk research and channel classification pipeline.

A two-stage multi-agent pipeline using the Microsoft Agent Framework SDK 1.2:
    Stage 1 — Enrichment agent performs live web research per retailer.
    Stage 2 — Classification agent assigns each retailer to a channel.

Public entry points:
    run_full_pipeline    — orchestrate end-to-end processing
    RetailerProfile      — pydantic schema for a single retailer
    CHANNEL_DEFINITIONS  — channel knowledge base
"""

from .channels import CHANNEL_DEFINITIONS
from .models import RetailerProfile
from .pipeline import run_full_pipeline

__all__ = [
    "run_full_pipeline",
    "RetailerProfile",
    "CHANNEL_DEFINITIONS",
]
