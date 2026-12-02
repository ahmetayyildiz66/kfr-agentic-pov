from pydantic import BaseModel, Field

from src.models.bounding_box import BoundingBox


class DocumentRegion(BaseModel):
    document_id: str = Field(min_length=1)
    page: int = Field(ge=1)
    text: str = Field(min_length=1)
    bounding_box: BoundingBox