
from app.services.rag import retrieve_information

question = "What are the hospital OPD timings?"

results = retrieve_information(question)

print("\nRETRIEVED HEALTHCARE INFORMATION\n")

for index, document in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Source:", document.metadata.get("source"))
    print("Content:", document.page_content)
    print("-" * 50)
