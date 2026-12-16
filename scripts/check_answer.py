
from app.services.answer import generate_answer

question = "What are the hospital OPD timings?"

result = generate_answer(question)

print("\nHEALTHCARE AGENT RESPONSE\n")

print("Question:", question)
print("Answer:", result["answer"])
print("Sources:", result["source"])
print("Latency:", result["latency_ms"], "ms")