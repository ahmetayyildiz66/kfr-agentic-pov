from decimal import Decimal
from typing import Self

from pydantic import BaseModel, Field, model_validator

from src.models.unit import Unit


class NormalizedValue(BaseModel):

    value: Decimal = Field(
        ge=0
    )

    unit: Unit


    @model_validator(mode="after")
    def validate_unit(self) -> Self:

        if self.unit != Unit.M3:
            raise ValueError(
                "Normalized water value "
                "must use m3"
            )

        return self