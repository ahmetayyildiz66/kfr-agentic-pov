from pydantic import BaseModel, Field

from src.models.formula_config import FormulaConfig


class SiteFormulaConfig(BaseModel):
    site_id: str = Field(
        min_length=1
    )

    formulas: dict[str, FormulaConfig]
