
from app.agents.graph import healthcare_graph


# Test 1: Normal patient question
normal_input = {
    "session_id": "test001",
    "question": "What are the hospital OPD timings?",
    "category": "",
    "priority": "",
    "context": None,
    "answer": "",
    "sources": [],
    "escalated": False
}

print("\n===== NORMAL QUESTION TEST =====")

normal_result = healthcare_graph.invoke(normal_input)

print("Question:", normal_result["question"])
print("Category:", normal_result["category"])
print("Priority:", normal_result["priority"])
print("Answer:", normal_result["answer"])
print("Sources:", normal_result["sources"])
print("Escalated:", normal_result["escalated"])


# Test 2: Emergency question
emergency_input = {
    "session_id": "test002",
    "question": "I am having severe chest pain and difficulty breathing",
    "category": "",
    "priority": "",
    "context": None,
    "answer": "",
    "sources": [],
    "escalated": False
}

print("\n===== EMERGENCY QUESTION TEST =====")

emergency_result = healthcare_graph.invoke(emergency_input)

print("Question:", emergency_result["question"])
print("Priority:", emergency_result["priority"])
print("Answer:", emergency_result["answer"])
print("Escalated:", emergency_result["escalated"])
