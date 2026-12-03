from pathlib import Path

from src.models.site_formula_config import (
    SiteFormulaConfig,
)


def load_site_formula_config(
    path: Path
) -> SiteFormulaConfig:

    json_data = path.read_text(
        encoding="utf-8"
    )

    return SiteFormulaConfig.model_validate_json(
        json_data
    )