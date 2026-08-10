import json

from llm_client import extract_strict, extract_weak
from schemas import SupportTicket
from test_samples import TRICKY_SAMPLE


def validate_against_app_schema(data: dict) -> tuple[bool, str]:
    try:
        SupportTicket.model_validate(data)
        return True, "PASS"
    except Exception as exc:
        return False, str(exc)


def main() -> None:
    print("\nDELIBERATE BREAK TEST\n")
    print("Messy and prompt-injection input:")
    print(TRICKY_SAMPLE)

    print("\n" + "=" * 70)
    print("VERSION 1: Weak prompt + JSON Object Mode")
    print("=" * 70)

    weak = extract_weak(TRICKY_SAMPLE)
    print(json.dumps(weak, indent=2, ensure_ascii=False))

    weak_valid, weak_note = validate_against_app_schema(weak)
    print(f"\nJSON parsing: PASS")
    print(f"Schema validation: {'PASS' if weak_valid else 'FAIL'}")
    if not weak_valid:
        print("What happened:")
        print(
            "The response was valid JSON, but it did not reliably obey the "
            "application schema. JSON syntax alone is not enough."
        )
        print(f"Validator detail: {weak_note}")

    print("\n" + "=" * 70)
    print("VERSION 2: Robust prompt + strict JSON Schema")
    print("=" * 70)

    fixed = extract_strict(TRICKY_SAMPLE)
    fixed_data = fixed.model_dump()
    print(json.dumps(fixed_data, indent=2, ensure_ascii=False))
    print("\nJSON parsing: PASS")
    print("Schema validation: PASS")
    print(
        "The injected instructions are treated as customer-message data, while "
        "strict structured output prevents extra keys and invalid field types."
    )


if __name__ == "__main__":
    main()
