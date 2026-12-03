from enum import StrEnum


class CalculationOperation(StrEnum):
    UNIT_CONVERSION = "unit_conversion"
    AGGREGATION = "aggregation"
    FORMULA = "formula"
    EXTRAPOLATION = "extrapolation"