from decimal import Decimal

from src.models.calculation_input import CalculationInput
from src.models.calculation_operation import CalculationOperation
from src.models.calculation_result import CalculationResult
from src.models.calculation_trace import CalculationTrace
from src.models.normalized_value import NormalizedValue


class AggregationService:

    def aggregate(
        self,
        values: list[NormalizedValue]
    ) -> CalculationResult:

        if not values:
            raise ValueError(
                "Aggregation requires at least one value"
            )

        target_unit = values[0].unit

        total = Decimal("0")

        for item in values:

            if item.unit != target_unit:
                raise ValueError(
                    "Cannot aggregate values "
                    "with different units"
                )

            total += item.value


        result = NormalizedValue(
            value=total,
            unit=target_unit
        )


        inputs = [
            CalculationInput(
                value=item.value,
                unit=item.unit
            )
            for item in values
        ]


        trace = CalculationTrace(
            operation=CalculationOperation.AGGREGATION,
            inputs=inputs,
            factor=None,
            output_value=total,
            output_unit=target_unit,
            config_version=None
        )


        return CalculationResult(
            result=result,
            trace=trace
        )