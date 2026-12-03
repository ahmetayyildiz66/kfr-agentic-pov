from pydantic import BaseModel

from src.models.calculation_trace import CalculationTrace
from src.models.normalized_value import NormalizedValue


class CalculationResult(BaseModel):
    result: NormalizedValue
    trace: CalculationTrace