from pydantic import BaseModel, Field

from src.models.data_quality_status import (
    DataQualityStatus,
)
from src.models.normalized_value import NormalizedValue


class ExtrapolatedValue(BaseModel):

    value: NormalizedValue

    data_quality_status: DataQualityStatus = (
        DataQualityStatus.EXTRAPOLATED
    )

    basis_statement: str = Field(
        min_length=1
    )
