import json

from src.models.extracted_observation import ExtractedObservation


schema = ExtractedObservation.model_json_schema()

print(
    json.dumps(
        schema,
        indent=2
    )
)