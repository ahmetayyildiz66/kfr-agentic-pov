from typing import Self

from pydantic import BaseModel, model_validator

from src.models.abstention_reason import AbstentionReason
from src.models.extracted_value import ExtractedValue
from src.models.extraction_status import ExtractionStatus


class ExtractionResult(BaseModel):
    status: ExtractionStatus

    extracted_value: ExtractedValue | None = None

    abstention_reason: AbstentionReason | None = None

    abstention_detail: str | None = None

    @model_validator(mode="after")
    def validate_result(self) -> Self:

        if self.status == ExtractionStatus.SUCCESS:

            if self.extracted_value is None:
                raise ValueError(
                    "Successful extraction requires an extracted value"
                )

            if self.abstention_reason is not None:
                raise ValueError(
                    "Successful extraction cannot have an abstention reason"
                )

        if self.status == ExtractionStatus.ABSTAINED:

            if self.extracted_value is not None:
                raise ValueError(
                    "Abstained extraction cannot contain an extracted value"
                )

            if self.abstention_reason is None:
                raise ValueError(
                    "Abstained extraction requires a reason"
                )

        return self