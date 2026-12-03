from decimal import Decimal
from typing import Self

from pydantic import BaseModel, Field, model_validator

from src.models.unit import Unit


class UnitConversionConfig(BaseModel):
    version: str = Field(min_length=1)

    target_unit: Unit

    conversions: dict[Unit, Decimal]

    @model_validator(mode="after")
    def validate_conversions(self) -> Self:

        for unit, factor in self.conversions.items():

            if factor <= 0:
                raise ValueError(
                    f"Conversion factor for "
                    f"{unit.value} must be positive"
                )
        target_factor = self.conversions.get(self.target_unit)

        if target_factor != Decimal("1"):
            raise ValueError(
            "Target unit conversion factor must be 1"
        )
        return self