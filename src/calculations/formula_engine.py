from src.models.calculation_input import CalculationInput
from src.models.calculation_operation import CalculationOperation
from src.models.calculation_result import CalculationResult
from src.models.calculation_trace import CalculationTrace
from src.models.formula_config import FormulaConfig
from src.models.formula_operation import FormulaOperation
from src.models.normalized_value import NormalizedValue


class FormulaEngine:

    def calculate(
        self,
        input_value: NormalizedValue,
        formula: FormulaConfig
    ) -> CalculationResult:

        if formula.operation == FormulaOperation.MULTIPLY:
            output_value = (
                input_value.value
                * formula.factor
            )

        else:
            raise ValueError(
                f"Unsupported formula operation: "
                f"{formula.operation.value}"
            )

        result = NormalizedValue(
            value=output_value,
            unit=formula.output_unit
        )

        trace = CalculationTrace(
            operation=CalculationOperation.FORMULA,
            inputs=[
                CalculationInput(
                    value=input_value.value,
                    unit=input_value.unit
                )
            ],
            factor=formula.factor,
            formula_id=formula.formula_id,
            formula_operation=formula.operation.value,
            output_value=output_value,
            output_unit=formula.output_unit,
            config_version=formula.version
        )

        return CalculationResult(
            result=result,
            trace=trace
        )