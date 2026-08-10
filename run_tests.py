import json

from llm_client import extract_strict
from test_samples import NORMAL_SAMPLES


def main() -> None:
    passed = 0
    results = []

    print("\nSTRUCTURED OUTPUT TEST SUITE\n")

    for sample in NORMAL_SAMPLES:
        print(f"Test {sample['id']}")
        print("Input:")
        print(sample["message"])

        try:
            ticket = extract_strict(sample["message"])
            data = ticket.model_dump()
            # This confirms the object is JSON serializable and valid.
            serialized = json.dumps(data, ensure_ascii=False)
            reparsed = json.loads(serialized)

            results.append(
                {
                    "id": sample["id"],
                    "input": sample["message"],
                    "output": reparsed,
                    "json_parse": "PASS",
                    "schema_validation": "PASS",
                }
            )
            passed += 1
            print("\nOutput:")
            print(json.dumps(reparsed, indent=2, ensure_ascii=False))
            print("\nJSON parse: PASS")
            print("Pydantic schema validation: PASS\n")
        except Exception as exc:
            results.append(
                {
                    "id": sample["id"],
                    "input": sample["message"],
                    "error": str(exc),
                    "json_parse": "FAIL",
                    "schema_validation": "FAIL",
                }
            )
            print(f"\nFAIL: {exc}\n")

        print("=" * 70)

    with open("outputs/test_results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2, ensure_ascii=False)

    print(f"\nPassed {passed}/{len(NORMAL_SAMPLES)} tests.")
    print("Saved results to outputs/test_results.json")


if __name__ == "__main__":
    main()
