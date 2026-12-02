import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from src.models.source_reference import SourceReference
from src.models.bounding_box import BoundingBox
from services.extraction_service import ExtractionService


load_dotenv()


llm = ChatOpenAI(
    model="gpt-4.1-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)


source = SourceReference(
    document_id="invoice-001",
    page=2,
    text="Water Usage: 1250 cbm",
    bounding_box=BoundingBox(
        left=0.62,
        top=0.41,
        width=0.14,
        height=0.04
    )
)


service = ExtractionService(llm)


result = service.extract(source)


print(
    result.model_dump_json(
        indent=2
    )
)