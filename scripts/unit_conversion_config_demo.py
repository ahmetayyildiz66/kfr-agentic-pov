import sys
from decimal import Decimal
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.config.unit_conversion_loader import (
    load_unit_conversion_config,
)
from src.calculations.unit_conversion import (
    UnitConversionService,
)
from src.models.unit import Unit


config = load_unit_conversion_config(
    PROJECT_ROOT / "config" / "water_units_v1.json"
)


converter = UnitConversionService(
    config
)


result = converter.convert(
    value=Decimal("1000"),
    unit=Unit.US_GALLON
)


print("Config version:")
print(config.version)


print("\nInput:")
print("1000 us_gallon")


print("\nOutput:")
print(
    result.value,
    result.unit.value
)