from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class SupportTicket(BaseModel):
    """Validated application object for a customer support message."""

    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(
        description="Customer name if explicitly present, otherwise null."
    )
    email: str | None = Field(
        description="Customer email if explicitly present, otherwise null."
    )
    issue_type: Literal[
        "billing",
        "technical",
        "account",
        "shipping",
        "refund",
        "general",
    ] = Field(description="Primary support issue category.")
    urgency: Literal["low", "medium", "high", "critical"] = Field(
        description="Urgency based only on the customer's situation."
    )
    summary: str = Field(
        min_length=1,
        max_length=220,
        description="Concise factual summary of the support request."
    )
    needs_human: bool = Field(
        description="True when a human should review or act on the request."
    )


# Explicit JSON Schema used by Groq Structured Outputs strict mode.
# Every field is required and optional values are represented with null,
# which is compatible with strict schema requirements.
SUPPORT_TICKET_JSON_SCHEMA = {
    "type": "object",
    "properties": {
        "name": {
            "anyOf": [{"type": "string"}, {"type": "null"}],
            "description": "Customer name if explicitly present, otherwise null.",
        },
        "email": {
            "anyOf": [{"type": "string"}, {"type": "null"}],
            "description": "Customer email if explicitly present, otherwise null.",
        },
        "issue_type": {
            "type": "string",
            "enum": [
                "billing",
                "technical",
                "account",
                "shipping",
                "refund",
                "general",
            ],
        },
        "urgency": {
            "type": "string",
            "enum": ["low", "medium", "high", "critical"],
        },
        "summary": {
            "type": "string",
            "description": "Concise factual summary of the support request.",
        },
        "needs_human": {
            "type": "boolean",
        },
    },
    "required": [
        "name",
        "email",
        "issue_type",
        "urgency",
        "summary",
        "needs_human",
    ],
    "additionalProperties": False,
}
