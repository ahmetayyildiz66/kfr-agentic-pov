import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from src.exceptions.extraction_error import ExtractionError
from src.models.extraction_status import ExtractionStatus
from src.models.processed_document import ProcessedDocument
from src.models.source_reference import SourceReference
from services.extraction_service import ExtractionService


load_dotenv()


llm = ChatOpenAI(
    model="gpt-4.1-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)


service = ExtractionService(llm)


document = ProcessedDocument(
    document_id="invoice-1500",

    sources=[
        SourceReference(
            document_id="invoice-1500",
            page=1,
            text="Invoice Number: 87325",
            bounding_box={
                "left": 0.10,
                "top": 0.10,
                "width": 0.30,
                "height": 0.04
            }
        ),

        SourceReference(
            document_id="invoice-1500",
            page=1,
            text="Previous Meter Reading: 10500",
            bounding_box={
                "left": 0.10,
                "top": 0.30,
                "width": 0.40,
                "height": 0.04
            }
        ),

        SourceReference(
            document_id="invoice-1500",
            page=1,
            text="Municipal Water Usage: 1250 cbm",
            bounding_box={
                "left": 0.10,
                "top": 0.45,
                "width": 0.45,
                "height": 0.04
            }
        ),

        SourceReference(
            document_id="invoice-1500",
            page=1,
            text="Total Amount: 3000 EUR",
            bounding_box={
                "left": 0.10,
                "top": 0.70,
                "width": 0.35,
                "height": 0.04
            }
        )
    ]
)


try:
    result = service.extract(document)

    print("\n=== EXTRACTION RESULT ===")
    print(
        result.model_dump_json(
            indent=2
        )
    )

    if result.status == ExtractionStatus.SUCCESS:

        observations = service.build_observations(
            document=document,
            result=result
        )

        print("\n=== OBSERVATIONS ===")

        for index, observation in enumerate(observations):
            print(f"\nObservation {index + 1}")
            print(
                observation.model_dump_json(
                    indent=2
                )
            )

    else:

        print("\n=== ABSTAINED ===")
        print(
            "Reason:",
            result.abstention_reason.value
        )

        print(
            "Detail:",
            result.abstention_detail
        )


except ExtractionError as error:

    print("\n=== EXTRACTION ERROR ===")
    print(error)