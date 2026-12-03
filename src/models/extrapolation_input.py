from decimal import Decimal
from typing import Self

from pydantic import BaseModel, Field, model_validator

from src.models.normalized_value import NormalizedValue
from src.models.period_unit import PeriodUnit


class ExtrapolationInput(BaseModel):

    value: NormalizedValue

    observed_period: Decimal = Field(
        gt=0
    )

    target_period: Decimal = Field(
        gt=0
    )

    period_unit: PeriodUnit

    @model_validator(mode="after")
    def validate_periods(self) -> Self:

        if self.target_period <= self.observed_period:
            raise ValueError(
                "Target period must be greater "
                "than observed period"
            )

        return self