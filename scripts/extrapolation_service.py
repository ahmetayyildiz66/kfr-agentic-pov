import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.calculations.extrapolation import (
    ExtrapolationService,
)
from src.models.extrapolation_input import (
    ExtrapolationInput,
)


data = ExtrapolationInput(
    value={
        "value": "9000",
        "unit": "m3"
    },

    observed_period="9",
    target_period="12",

    period_unit="month"
)


service = ExtrapolationService()


result = service.extrapolate(
    data
)


print(
    result.model_dump_json(
        indent=2
    )
)