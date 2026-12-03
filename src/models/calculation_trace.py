from decimal import Decimal

from pydantic import BaseModel, Field

from src.models.calculation_operation import CalculationOperation
from src.models.unit import Unit


class CalculationTrace(BaseModel):
    operation: CalculationOperation

    input_value: Decimal = Field(ge=0)
    input_unit: Unit

    factor: Decimal = Field(gt=0)

    output_value: Decimal = Field(ge=0)
    output_unit: Unit

    config_version: str = Field(min_length=1)