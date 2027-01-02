"""Data Access Domain Entities."""

from dataclasses import dataclass


@dataclass
class DatasetDescriptor:
    """Describes a dataset source."""

    name: str
    path: str
    format: str  # "parquet", "json", "csv"
    columns: list[str] | None = None
