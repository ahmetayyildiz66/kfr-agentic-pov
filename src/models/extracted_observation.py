from pydantic import BaseModel

from src.models.extracted_value import ExtractedValue
from src.models.source_reference import SourceReference

class ExtractedObservation(BaseModel):
    extracted_value: ExtractedValue
    source: SourceReference