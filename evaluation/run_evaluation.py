
import json
from pathlib import Path

from app.agents.graph import healthcare_graph


# Load evaluation questions
file_path = Path(__file__).with_name("test_questions.json")

with open(file_path, "r", encoding="utf-8") as file:
    test_cases = json.load(file)


passed = 0
failed = 0

print("\n===== HEALTHCARE AI AGENT EVALUATION =====\n")

for index, test in enumerate(test_cases, start=1):

    question = test["question"]
    expected_category = test["expected_category"]

    input_state = {
        "session_id": f"evaluation_{index}",
        "question": question,
        "category": "",
        "priority": "",
        "context": None,
        "answer": "",
        "sources": [],
        "escalated": False
    }

    result = healthcare_graph.invoke(input_state)

    # Check emergency questions separately
    if expected_category == "emergency":
        is_correct = (
            result["priority"] == "emergency"
            and result["escalated"] is True
            and "112" in result["answer"]
        )
    else:
        is_correct = (
            result["category"] == expected_category
            and result["priority"] == "normal"
            and bool(result["answer"])
        )

    if is_correct:
        passed += 1
        status = "PASSED"
    else:
        failed += 1
        status = "FAILED"

    print(f"Test {index}: {status}")
    print("Question:", question)
    print("Expected category:", expected_category)
    print("Actual category:", result["category"])
    print("Actual priority:", result["priority"])
    print("-" * 50)


print("\n===== EVALUATION SUMMARY =====")
print("Total tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)

if failed == 0:
    print("All evaluation checks passed!")
else:
    print("Some evaluation checks need attention.")
