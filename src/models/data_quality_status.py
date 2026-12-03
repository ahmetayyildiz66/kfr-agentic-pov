from enum import StrEnum

class DataQualityStatus(StrEnum):
    EXACT = "exact"
    EXTRAPOLATED = "extrapolated"
    ESTIMATED = "estimated"