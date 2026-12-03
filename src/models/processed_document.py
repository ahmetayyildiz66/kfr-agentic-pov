from pydantic import BaseModel, Field, model_validator
from typing import Self

from src.models.source_reference import SourceReference

class ProcessedDocument(BaseModel):
    document_id: str = Field(min_length=1)
    sources: list[SourceReference] = Field(
        min_length=1
    )

    @model_validator(mode="after")
    def validate_source_document_ids(self) -> Self:
        for source in self.sources:
            if source.document_id != self.document_id:
                raise ValueError(
                    "All source references must belong "
                    "to the processed document"
                )

        return self