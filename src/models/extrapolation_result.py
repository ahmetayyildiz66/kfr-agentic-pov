from pydantic import BaseModel

from src.models.calculation_trace import CalculationTrace
from src.models.extrapolated_value import ExtrapolatedValue


class ExtrapolationResult(BaseModel):
    result: ExtrapolatedValue
    trace: CalculationTrace