from src.models.calculation_input import CalculationInput
from src.models.calculation_operation import CalculationOperation
from src.models.calculation_trace import CalculationTrace
from src.models.extrapolated_value import ExtrapolatedValue
from src.models.extrapolation_input import ExtrapolationInput
from src.models.extrapolation_result import ExtrapolationResult


class ExtrapolationService:

    def extrapolate(
        self,
        data: ExtrapolationInput
    ) -> ExtrapolationResult:

        output_value = (
            data.value.value
            / data.observed_period
            * data.target_period
        )

        basis_statement = (
            f"{data.observed_period} "
            f"{data.period_unit.value}(s) of actual data "
            f"extrapolated linearly to "
            f"{data.target_period} "
            f"{data.period_unit.value}(s)."
        )

        result = ExtrapolatedValue(
            value={
                "value": output_value,
                "unit": data.value.unit,
            },
            basis_statement=basis_statement
        )

        trace = CalculationTrace(
            operation=CalculationOperation.EXTRAPOLATION,

            inputs=[
                CalculationInput(
                    value=data.value.value,
                    unit=data.value.unit
                )
            ],

            observed_period=data.observed_period,
            target_period=data.target_period,
            period_unit=data.period_unit.value,

            output_value=output_value,
            output_unit=data.value.unit
        )

        return ExtrapolationResult(
            result=result,
            trace=trace
        )