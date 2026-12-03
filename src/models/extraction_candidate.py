from pydantic import BaseModel, Field

from src.models.extracted_value import ExtractedValue

class ExtractedCandidate(BaseModel):
    source_index: int = Field(
        ge=0,
        description=(
            "Index of the source region "
            "inside ProcessedDocument.sources"
        )
    )

    extracted_value: ExtractedValue