from pydantic import BaseModel, Field, model_validator

from src.models.unit import Unit
from src.models.source_reference import SourceReference


class ExtractedObservation(BaseModel):
    value: float = Field(
        ge=0,
        description="Numeric value extracted from the source"
    )

    unit: Unit

    source: SourceReference

    confidence: float | None = Field(
        default=None,
        ge=0,
        le=1
    )

    requires_review: bool = False

observation = ExtractedObservation(
    value=1250,
    unit="cbm",
    source={
        "document_id": "invoice-001",
        "page": 2,
        "text": "Water Usage: 1250 cbm",
        "bounding_box": {
            "left": 0.62,
            "top": 0.41,
            "width": 0.14,
            "height": 0.04
        }
    },
    confidence=0.97
)
print(observation.model_dump())

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from src.models.extracted_observation import ExtractedObservation


load_dotenv()


llm = ChatOpenAI(
    model="gpt-4.1-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)