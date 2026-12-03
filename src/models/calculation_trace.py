from decimal import Decimal

from pydantic import BaseModel, Field

from src.models.calculation_input import CalculationInput
from src.models.calculation_operation import CalculationOperation
from src.models.unit import Unit


class CalculationTrace(BaseModel):

    operation: CalculationOperation

    inputs: list[CalculationInput] = Field(
        min_length=1
    )
    formula_id: str | None = None

    formula_operation: str | None = None

    factor: Decimal | None = None

    output_value: Decimal = Field(
        ge=0
    )

    output_unit: Unit

    config_version: str | None = None