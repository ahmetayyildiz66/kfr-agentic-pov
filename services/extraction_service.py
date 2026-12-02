from langchain_openai import ChatOpenAI

from src.exceptions.extraction_error import ExtractionError
from src.models.extracted_observation import ExtractedObservation
from src.models.source_reference import SourceReference


class ExtractionService:

    def __init__(self, llm: ChatOpenAI):
        self.structured_llm = (
            llm
            .with_structured_output(ExtractedObservation)
            .with_retry(
                stop_after_attempt=3
            )
        )

    def extract(
        self,
        source: SourceReference
    ) -> ExtractedObservation:

        prompt = self._build_prompt(source)

        try:
            return self.structured_llm.invoke(prompt)

        except Exception as error:
            raise ExtractionError(
                f"Extraction failed for document "
                f"{source.document_id}, "
                f"page {source.page}"
            ) from error

    def _build_prompt(
        self,
        source: SourceReference
    ) -> str:

        return f"""
        Extract the water observation from the following document data.

        Do not invent any information.
        Use only the provided document data.

        DOCUMENT ID:
        {source.document_id}

        PAGE:
        {source.page}

        TEXT:
        {source.text}

        BOUNDING BOX:
        left={source.bounding_box.left}
        top={source.bounding_box.top}
        width={source.bounding_box.width}
        height={source.bounding_box.height}
        """