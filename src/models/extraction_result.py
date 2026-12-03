from typing import Self

from pydantic import BaseModel, Field, model_validator

from src.models.abstention_reason import AbstentionReason
from src.models.extraction_candidate import ExtractedCandidate
from src.models.extraction_status import ExtractionStatus


class ExtractionResult(BaseModel):
    status: ExtractionStatus

    candidates: list[ExtractedCandidate] = Field(
        default_factory=list
    )

    abstention_reason: AbstentionReason | None = None
    abstention_detail: str | None = None

    @model_validator(mode="after")
    def validate_result(self) -> Self:

        if self.status == ExtractionStatus.SUCCESS:
            if not self.candidates:
                raise ValueError(
                    "Successful extraction requires "
                    "at least one candidate"
                )

            if self.abstention_reason is not None:
                raise ValueError(
                    "Successful extraction cannot have "
                    "an abstention reason"
                )

        if self.status == ExtractionStatus.ABSTAINED:
            if self.candidates:
                raise ValueError(
                    "Abstained extraction cannot "
                    "contain candidates"
                )

            if self.abstention_reason is None:
                raise ValueError(
                    "Abstained extraction requires "
                    "a reason"
                )

        return self