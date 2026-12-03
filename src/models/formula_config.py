from decimal import Decimal

from pydantic import BaseModel, Field

from src.models.formula_operation import FormulaOperation
from src.models.unit import Unit


class FormulaConfig(BaseModel):
    formula_id: str = Field(
        min_length=1
    )

    version: str = Field(
        min_length=1
    )

    operation: FormulaOperation

    factor: Decimal = Field(
        ge=0
    )

    output_unit: Unit