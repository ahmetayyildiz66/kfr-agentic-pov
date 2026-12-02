from typing import Self

from pydantic import BaseModel, Field, model_validator


class BoundingBox(BaseModel):
    left: float = Field(ge=0, le=1)
    top: float = Field(ge=0, le=1)
    width: float = Field(gt=0, le=1)
    height: float = Field(gt=0, le=1)

    @model_validator(mode="after")
    def validate_bounds(self) -> Self:

        if self.left + self.width > 1:
            raise ValueError(
                "Bounding box exceeds page width"
            )

        if self.top + self.height > 1:
            raise ValueError(
                "Bounding box exceeds page height"
            )

        return self