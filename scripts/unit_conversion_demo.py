from decimal import Decimal

from src.calculations.unit_conversion import UnitConversionService
from src.models.unit import Unit


converter = UnitConversionService()


tests = [
    (
        Decimal("1000"),
        Unit.US_GALLON
    ),
    (
        Decimal("2"),
        Unit.CCF
    ),
    (
        Decimal("1250"),
        Unit.CBM
    ),
    (
        Decimal("500"),
        Unit.M3
    ),
]


for value, unit in tests:

    result = converter.convert_to_m3(
        value=value,
        unit=unit
    )

    print(
        f"{value} {unit.value}"
        f" -> "
        f"{result.value} {result.unit.value}"
    )
