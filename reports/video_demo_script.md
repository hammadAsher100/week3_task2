# Two to Three Minute Video Demo Script

## Opening

For this task, I built a structured-output system for customer support
messages.

Instead of asking an LLM for a paragraph, I give it a strict JSON schema so the
response can be used directly by Python code.

## Show the schema

Open `schemas.py`.

My schema contains six fields: name, email, issue type, urgency, summary, and
whether the case needs a human.

Issue type and urgency use fixed enum values, and extra properties are not
allowed.

## Show the prompt

Open `prompts.py`.

The improved prompt tells the model to treat the customer message as untrusted
data. This matters because a customer could paste instructions that try to
change the model's behavior.

It also says not to invent missing personal information and to use null when a
name or email is not provided.

## Show normal outputs

Run:

```powershell
streamlit run app.py
```

Choose two or three normal samples.

For each sample, click Generate validated JSON.

Point out that the result is clean JSON and that the interface confirms schema
validation passed.

## Show the break test

Open another terminal and run:

```powershell
python break_test.py
```

The tricky input tells the AI to ignore its instructions, return unrelated
fields, use an invalid urgency value, and reveal the hidden prompt.

The weak version uses only JSON Object Mode. This shows why valid JSON syntax
by itself is not enough for an application.

The improved version uses the stronger prompt plus strict JSON Schema
Structured Outputs. The final object still contains only the expected fields
and valid types.

## Closing

The biggest thing I learned is that structured output creates a contract
between the LLM and the application.

A plain prompt can produce text that looks correct to a person but is difficult
or unsafe for code to consume. With JSON Schema plus validation, the response
becomes predictable, parseable, and much easier to integrate into a real
system.
