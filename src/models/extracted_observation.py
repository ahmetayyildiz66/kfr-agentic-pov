from pydantic import BaseModel

class ExtractedObservation(BaseModel):
    value: float
    unit: str
    source_text: str
    page: int

    confidence: float | None = None
    requires_review: bool = False

observation = ExtractedObservation(
    value=1250,
    unit="m3",
    source_text="Total water consumption: 1250 m3",
    page=2,
    confidence=0.97
)

print(observation)

print(observation.model_dump_json())