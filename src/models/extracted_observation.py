from pydantic import BaseModel, Field

from src.models.unit import Unit


class ExtractedObservation(BaseModel):
    value: float = Field(
        ge=0,
        description="Numeric value extracted from the source"
    )

    unit: Unit

    source_text: str = Field(
        min_length=1,
        description="Verbatim text supporting the extracted value"
    )

    page: int = Field(
        ge=1,
        description="Page containing the extracted value"
    )

    confidence: float | None = Field(
        default=None,
        ge=0,
        le=1,
        description="Extraction confidence between 0 and 1"
    )

    requires_review: bool = False