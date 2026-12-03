import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from services.aggregation import AggregationService
from src.models.normalized_value import NormalizedValue


service = AggregationService()


calculation = service.aggregate([
    NormalizedValue(
        value="100",
        unit="m3"
    ),
    NormalizedValue(
        value="120",
        unit="m3"
    ),
    NormalizedValue(
        value="115",
        unit="m3"
    ),
])


print("=== RESULT ===")

print(
    calculation.result.value,
    calculation.result.unit.value
)


print("\n=== TRACE ===")

print(
    calculation.trace.model_dump_json(
        indent=2
    )
)