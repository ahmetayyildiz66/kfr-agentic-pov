from decimal import Decimal

from src.models.normalized_value import NormalizedValue
from src.models.unit import Unit
from src.models.unit_conversion_config import (UnitConversionConfig,)


class UnitConversionService:

    def __init__(
        self,
        config: UnitConversionConfig
    ):
        self.config = config

    def convert(
        self,
        value: Decimal,
        unit: Unit
    ) -> NormalizedValue:

        factor = self.config.conversions.get(
            unit
        )

        if factor is None:
            raise ValueError(
                f"No conversion configured for "
                f"{unit.value}"
            )

        normalized_value = (
            value * factor
        )

        return NormalizedValue(
            value=normalized_value,
            unit=self.config.target_unit
        )