from pydantic import BaseModel, Field, model_validator

from src.models.unit import Unit
from src.models.source_reference import SourceReference


class ExtractedObservation(BaseModel):
    value: float = Field(
        ge=0,
        description="Numeric value extracted from the source"
    )

    unit: Unit

    source: SourceReference

    confidence: float | None = Field(
        default=None,
        ge=0,
        le=1
    )

    requires_review: bool = False
