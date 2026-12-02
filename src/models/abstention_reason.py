from enum import Enum

class AbstentionReason(str, Enum):
    UNKNOWN_UNIT = "unknown_unit"
    AMBIGUOUS_VALUE = "ambiguous_value"
    LOW_CONFIDENCE = "low_confidence"
    POOR_IMAGE = "poor_image"
    MISSING_SOURCE = "missing_source"