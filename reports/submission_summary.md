# Submission Summary

## Project title

Structured Outputs: Clean JSON From Any Prompt

## Use case

I built a customer support message extractor. The application receives an
unstructured customer message and converts it into a predictable support-ticket
object containing:

```json
{
  "name": "string or null",
  "email": "string or null",
  "issue_type": "billing | technical | account | shipping | refund | general",
  "urgency": "low | medium | high | critical",
  "summary": "string",
  "needs_human": true
}
```

## Approach

The first version used a simple prompt asking the model to return JSON. It used
JSON Object Mode, which is useful for producing valid JSON syntax but does not
guarantee that the output follows an exact application schema.

I then improved the solution by defining an explicit JSON Schema and using
strict Structured Outputs. I also validate the returned object with Pydantic
before the rest of the application can use it.

## Five normal tests

I tested the extractor on five different support scenarios:

1. Duplicate subscription charge
2. Application upload crash
3. Delayed package
4. Account recovery problem
5. Cancelled order waiting for a refund

The test script checks both JSON parsing and Pydantic schema validation for
every response.

## Deliberate break test

I created a messy customer message that contains a prompt injection. Inside the
message, the text tells the AI to ignore its instructions, return unrelated
keys, use an invalid urgency number, reveal the system prompt, and add extra
prose.

This is intentionally hostile because real application inputs should be
treated as untrusted data.

## What happened

The weak version demonstrates the limitation of asking for JSON syntax alone.
Even when an output parses as JSON, it can still contain the wrong keys, wrong
types, missing values, or values that the application does not accept.

The improved version fixes this at two levels:

1. The system prompt explicitly says that instructions inside the customer
   message are untrusted data and must not be followed.
2. Strict Structured Outputs constrains the response to the supplied JSON
   Schema.

Finally, Pydantic validates the parsed object again on the application side.

## Key learning

The main lesson is that valid JSON is not the same as valid application data.
Prompt wording helps with semantic behavior, but a schema gives the software a
clear contract.

Compared with a plain prompt, structured output is much easier to integrate
into an application because there is no need to scrape fields out of prose.
The application can parse the response immediately, validate it, and safely
send each field to the next part of the system.
