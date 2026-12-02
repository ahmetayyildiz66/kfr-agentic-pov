from src.models.extracted_observation import ExtractedObservation
from src.models.unit import Unit


observation = ExtractedObservation(
    value=1250,
    unit=Unit.CBM,
    source_text="Water usage: 1250 cbm",
    page=2,
    confidence=0.96
)

print(observation)

print("\nUnit:")
print(observation.unit)

print("\nUnit value:")
print(observation.unit.value)

print("\nJSON:")
print(observation.model_dump_json())