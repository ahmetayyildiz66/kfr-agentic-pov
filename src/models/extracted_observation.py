from pydantic import BaseModel, Field

class ExtractedObservation(BaseModel):
    value: float = Field(ge=0)

    unit: str = Field(min_length=1)

    source_text: str = Field(min_length=1)

    page: int = Field(ge=1)

    confidence: float = Field(
        default=None,
        ge=0,
        le=1
    )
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