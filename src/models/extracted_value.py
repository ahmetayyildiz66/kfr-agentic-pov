from pydantic import BaseModel, Field

from src.models.unit import Unit

class ExtractedValue(BaseModel):
    value: float = Field(
        ge=0,
        description="Numeric value extracted from the source text"
    )

    unit: Unit = Field(
        description="Unit exactly as represented by the source"
    )