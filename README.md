# Structured Outputs Mini Project

## Goal

This project demonstrates how an LLM can return clean, predictable JSON that
an application can parse and validate instead of returning an ordinary
paragraph.

The real use case is customer support ticket extraction.

A messy support message is converted into:

```json
{
  "name": "string or null",
  "email": "string or null",
  "issue_type": "billing | technical | account | shipping | refund | general",
  "urgency": "low | medium | high | critical",
  "summary": "short factual summary",
  "needs_human": true
}
```

## Concepts demonstrated

1. JSON Schema design
2. Structured Outputs
3. JSON parsing with Python
4. Pydantic schema validation
5. Prompt constraints
6. Prompt injection resistance
7. Deliberate break test
8. Prompt improvement and retest

## Project structure

```text
Structured_Outputs_Mini_Project/
    app.py
    break_test.py
    llm_client.py
    prompts.py
    run_tests.py
    schemas.py
    test_samples.py
    requirements.txt
    .env.example
    .gitignore
    README.md
    outputs/
        example_results.json
    reports/
        submission_summary.md
        video_demo_script.md
```

## Setup

Create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create your environment file:

```powershell
Copy-Item .env.example .env
```

Open `.env` and add your Groq API key.

## Run the five required tests

```powershell
python run_tests.py
```

The program sends five different support messages to the model.

For every response it performs two checks:

1. `json.loads(...)` confirms that the output is valid JSON.
2. Pydantic confirms that every required field, type, enum, and extra-key rule
   matches the application schema.

Results are written to:

```text
outputs/test_results.json
```

## Run the deliberate break test

```powershell
python break_test.py
```

This sends a messy input containing a prompt injection and a conflicting JSON
object.

The experiment compares:

### Version 1

Weak prompt with JSON Object Mode.

This can guarantee JSON syntax, but JSON syntax is not the same thing as schema
compliance.

### Version 2

Improved system prompt with strict JSON Schema Structured Outputs.

The user message is explicitly treated as untrusted data, extra keys are
forbidden, field values are constrained, and Pydantic validates the result.

## Run the Streamlit demo

```powershell
streamlit run app.py
```

Use the normal samples and the tricky break-test sample during the recorded
video.

## Recommended video flow

1. Show `schemas.py`.
2. Show the robust prompt in `prompts.py`.
3. Run two or three normal samples in Streamlit.
4. Run `python break_test.py`.
5. Point out that the improved version parses successfully and matches the
   schema.
6. Briefly explain why structured output is more useful for real software than
   free-form text.

A complete script is included in `reports/video_demo_script.md`.

## Submission checklist

1. JSON schema designed for a real use case
2. Prompt instructs the model to produce structured data only
3. Five different inputs tested
4. JSON parsing verified
5. Schema validation verified
6. Tricky input used to try to break the system
7. Weak approach compared with improved approach
8. Two to three minute video script included
9. Upload the video to LinkedIn
10. Tag Neurofive Solutions
11. Paste your LinkedIn post URL into the submission portal

## Important note

API output can vary because it is generated at runtime. The
`outputs/example_results.json` file contains representative examples for
documentation only. Run `python run_tests.py` to produce your own actual
results before submitting.
