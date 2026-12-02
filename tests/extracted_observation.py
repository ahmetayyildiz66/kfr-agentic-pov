from src.models.extracted_observation import ExtractedObservation


observation = ExtractedObservation(
    value=1250,
    unit="m3",
    source_text="Total water consumption: 1250 m3",
    page=2
)

print(observation)