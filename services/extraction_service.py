from langchain_openai import ChatOpenAI

from src.exceptions.extraction_error import ExtractionError
from src.models.extraction_result import ExtractionResult
from src.models.source_reference import SourceReference


class ExtractionService:

    def __init__(self, llm: ChatOpenAI):
        self.structured_llm = (
            llm
            .with_structured_output(ExtractionResult)
            .with_retry(
                stop_after_attempt=3
            )
        )

    def extract(
        self,
        source: SourceReference
    ) -> ExtractionResult:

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
        Extract the water value and its unit from the source text.

        Use only the provided text.

        Do not convert the unit.
        Do not calculate or normalize the value.
        Do not guess missing information.

        If both the value and unit can be reliably determined,
        return a successful result.

        If either cannot be reliably determined,
        return an abstained result with a reason.

        SOURCE TEXT:
        {source.text}
        """