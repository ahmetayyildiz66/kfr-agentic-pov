from src.models.extracted_observation import ExtractedObservation


observation = ExtractedObservation(
    value=1250,
    unit="cbm",

    source={
        "document_id": "invoice-001",
        "page": 2,
        "text": "Water Usage: 1250 cbm",

        "bounding_box": {
            "left": 0.62,
            "top": 0.41,
            "width": 0.14,
            "height": 0.04
        }
    },

    confidence=0.97
)


print(observation)