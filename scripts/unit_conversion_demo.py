from decimal import Decimal
from pathlib import Path

from src.calculations.unit_conversion import UnitConversionService
from src.config.unit_conversion_loader import (
    load_unit_conversion_config,
)
from src.models.unit import Unit


config = load_unit_conversion_config(
    Path("config/water_units_v1.json")
)


converter = UnitConversionService(
    config
)


calculation = converter.convert(
    value=Decimal("1000"),
    unit=Unit.US_GALLON
)


print("=== RESULT ===")

print(
    calculation.result.value,
    calculation.result.unit.value
)


print("\n=== TRACE ===")

print(
    calculation.trace.model_dump_json(
        indent=2
    )
)