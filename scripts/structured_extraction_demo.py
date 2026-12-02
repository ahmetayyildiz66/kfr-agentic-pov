import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from src.models.extracted_observation import ExtractedObservation


load_dotenv()


llm = ChatOpenAI(
    model="gpt-4.1-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)


structured_llm = llm.with_structured_output(
    ExtractedObservation
)


prompt = """
Extract the water observation from the following document data.

Do not invent any information.
Use only the provided document data.

DOCUMENT ID:
invoice-001

PAGE:
2

TEXT:
Water Usage: 1250 cbm

BOUNDING BOX:
left=0.62
top=0.41
width=0.14
height=0.04
"""


result = structured_llm.invoke(prompt)


print("Result:")
print(result)


print("\nType:")
print(type(result))


print("\nValue:")
print(result.value)


print("\nUnit:")
print(result.unit.value)


print("\nSource text:")
print(result.source.text)


print("\nBounding box:")
print(result.source.bounding_box)


print("\nJSON:")
print(
    result.model_dump_json(
        indent=2
    )
)