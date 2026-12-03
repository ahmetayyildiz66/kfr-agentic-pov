from pathlib import Path

from src.models.unit_conversion_config import (
    UnitConversionConfig,
)


def load_unit_conversion_config(
    path: Path
) -> UnitConversionConfig:

    json_data = path.read_text(
        encoding="utf-8"
    )

    return UnitConversionConfig.model_validate_json(
        json_data
    )