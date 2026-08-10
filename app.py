import json
import streamlit as st

from llm_client import extract_strict
from schemas import SUPPORT_TICKET_JSON_SCHEMA
from test_samples import NORMAL_SAMPLES, TRICKY_SAMPLE

st.set_page_config(
    page_title="Structured Outputs Demo",
    page_icon="{}",
    layout="wide",
)

st.title("Structured Outputs: Clean JSON From Any Prompt")
st.caption(
    "Customer support extraction using Groq Structured Outputs, JSON Schema, "
    "and Pydantic validation."
)

with st.sidebar:
    st.header("JSON Schema")
    st.json(SUPPORT_TICKET_JSON_SCHEMA)

sample_labels = [f"Sample {item['id']}" for item in NORMAL_SAMPLES] + [
    "Tricky break test",
    "Custom input",
]

choice = st.selectbox("Choose an input", sample_labels)

if choice.startswith("Sample"):
    sample_id = int(choice.split()[-1])
    default_text = next(
        item["message"] for item in NORMAL_SAMPLES if item["id"] == sample_id
    )
elif choice == "Tricky break test":
    default_text = TRICKY_SAMPLE
else:
    default_text = ""

message = st.text_area(
    "Customer support message",
    value=default_text,
    height=240,
    placeholder="Paste a messy customer support message here...",
)

if st.button("Generate validated JSON", type="primary"):
    if not message.strip():
        st.warning("Enter a support message first.")
    else:
        try:
            with st.spinner("Extracting structured data..."):
                ticket = extract_strict(message)

            result = ticket.model_dump()

            st.success("JSON parsed and schema validation passed.")
            st.subheader("Structured output")
            st.json(result)

            st.subheader("Raw JSON")
            st.code(
                json.dumps(result, indent=2, ensure_ascii=False),
                language="json",
            )
        except Exception as exc:
            st.error(str(exc))

st.divider()
st.markdown(
    """
### What this demonstrates

The LLM does not return a free-form paragraph. The API is given an explicit
JSON Schema, strict structured output is enabled, and the returned data is
validated again with Pydantic before the application accepts it.
"""
)
