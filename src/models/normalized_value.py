from decimal import Decimal

from pydantic import BaseModel, Field

from src.models.unit import Unit


class NormalizedValue(BaseModel):

    value: Decimal = Field(
        ge=0
    )

    unit: Unit