from langchain_openai import ChatOpenAI

from src.exceptions.extraction_error import ExtractionError
from src.models.extracted_observation import ExtractedObservation
from src.models.extraction_result import ExtractionResult
from src.models.extraction_status import ExtractionStatus
from src.models.processed_document import ProcessedDocument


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
        document: ProcessedDocument
    ) -> ExtractionResult:

        prompt = self._build_prompt(document)

        try:
            return self.structured_llm.invoke(prompt)

        except Exception as error:
            raise ExtractionError(
                f"Extraction failed for document "
                f"{document.document_id}"
            ) from error

    def build_observations(
        self,
        document: ProcessedDocument,
        result: ExtractionResult
    ) -> list[ExtractedObservation]:

        if result.status != ExtractionStatus.SUCCESS:
            return []

        observations: list[ExtractedObservation] = []

        for candidate in result.candidates:

            if candidate.source_index >= len(document.sources):
                raise ExtractionError(
                    f"LLM returned invalid source index "
                    f"{candidate.source_index} for document "
                    f"{document.document_id}"
                )

            source = document.sources[
                candidate.source_index
            ]

            observation = ExtractedObservation(
                extracted_value=candidate.extracted_value,
                source=source
            )

            observations.append(observation)

        return observations

    def _build_prompt(
        self,
        document: ProcessedDocument
    ) -> str:

        regions: list[str] = []

        for index, source in enumerate(document.sources):
            regions.append(
                f"""
REGION {index}
PAGE: {source.page}
TEXT: {source.text}
""".strip()
            )

        regions_text = "\n\n".join(regions)

        return f"""
Identify all source regions that contain relevant
water reporting values.

For every relevant region:
- return the source index,
- return the exact numeric value,
- return the unit exactly as represented by the source.

Do not:
- convert units,
- perform arithmetic,
- normalize values,
- select monetary amounts,
- select invoice identifiers,
- guess missing information.

If no reliable water reporting value can be determined,
return an abstained result with the appropriate reason.

DOCUMENT:
{document.document_id}

REGIONS:

{regions_text}
""".strip()