from decimal import Decimal

from src.models.normalized_value import NormalizedValue
from src.models.unit import Unit


class UnitConversionService:

    _TO_M3 = {
        Unit.M3: Decimal("1"),
        Unit.CBM: Decimal("1"),
        Unit.US_GALLON: Decimal("0.003785411784"),
        Unit.CCF: Decimal("2.8316846592"),
    }

    def convert_to_m3(
        self,
        value: Decimal,
        unit: Unit
    ) -> NormalizedValue:

        factor = self._TO_M3[unit]

        normalized_value = value * factor

        return NormalizedValue(
            value=normalized_value,
            unit=Unit.M3
        )