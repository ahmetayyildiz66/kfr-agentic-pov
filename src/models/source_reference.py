from pydantic import BaseModel, Field, field_validator

from src.models.bounding_box import BoundingBox


class SourceReference(BaseModel):
    document_id: str = Field(min_length=1)
    page: int = Field(ge=1)
    text: str = Field(min_length=1)
    bounding_box: BoundingBox

    @field_validator("text")
    @classmethod
    def text_must_not_be_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError(
                "Source text cannot be blank"
            )

        return value