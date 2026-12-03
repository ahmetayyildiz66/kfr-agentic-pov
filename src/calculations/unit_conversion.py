from decimal import Decimal

from src.models.calculation_operation import CalculationOperation
from src.models.calculation_result import CalculationResult
from src.models.calculation_trace import CalculationTrace
from src.models.normalized_value import NormalizedValue
from src.models.unit import Unit
from src.models.unit_conversion_config import UnitConversionConfig


class UnitConversionService:

    def __init__(
        self,
        config: UnitConversionConfig
    ):
        self.config = config

    def convert(
        self,
        value: Decimal,
        unit: Unit
    ) -> CalculationResult:

        factor = self.config.conversions.get(
            unit
        )

        if factor is None:
            raise ValueError(
                f"No conversion configured for "
                f"{unit.value}"
            )

        normalized_value = value * factor

        result = NormalizedValue(
            value=normalized_value,
            unit=self.config.target_unit
        )

        trace = CalculationTrace(
            operation=CalculationOperation.UNIT_CONVERSION,
            input_value=value,
            input_unit=unit,
            factor=factor,
            output_value=normalized_value,
            output_unit=self.config.target_unit,
            config_version=self.config.version
        )

        return CalculationResult(
            result=result,
            trace=trace
        )