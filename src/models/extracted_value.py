from decimal import Decimal

from pydantic import BaseModel, Field

from src.models.unit import Unit


class ExtractedValue(BaseModel):
    value: Decimal = Field(
        ge=0,
        description=(
            "Numeric value exactly as represented "
            "by the source"
        )
    )

    unit: Unit = Field(
        description=(
            "Unit exactly as represented "
            "by the source"
        )
    )