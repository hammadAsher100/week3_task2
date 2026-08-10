import json
import os

from dotenv import load_dotenv
from groq import Groq
from pydantic import ValidationError

from prompts import ROBUST_PROMPT, WEAK_PROMPT
from schemas import SUPPORT_TICKET_JSON_SCHEMA, SupportTicket

load_dotenv()

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


def get_client() -> Groq:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is missing. Copy .env.example to .env and add your key."
        )
    return Groq(api_key=api_key)


def extract_weak(message: str) -> dict:
    """
    First version used for the deliberate break experiment.
    JSON Object Mode guarantees JSON syntax, but does not enforce our schema.
    """
    client = get_client()
    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": WEAK_PROMPT},
            {"role": "user", "content": message},
        ],
        response_format={"type": "json_object"},
    )
    return json.loads(response.choices[0].message.content or "{}")


def extract_strict(message: str) -> SupportTicket:
    """
    Improved version.
    Groq strict Structured Outputs constrains generation to the JSON Schema,
    then Pydantic performs application-side validation as a second check.
    """
    client = get_client()

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": ROBUST_PROMPT},
            {"role": "user", "content": message},
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "support_ticket",
                "strict": True,
                "schema": SUPPORT_TICKET_JSON_SCHEMA,
            },
        },
    )

    raw_text = response.choices[0].message.content or "{}"
    parsed = json.loads(raw_text)

    try:
        return SupportTicket.model_validate(parsed)
    except ValidationError as exc:
        raise RuntimeError(f"Schema validation failed: {exc}") from exc
