
import time

from langchain_core.prompts import ChatPromptTemplate

from app.services.llm import get_llm
from app.services.rag import retrieve_information


def extract_response_text(content):
    """Extract readable text from Gemini responses."""

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        text_parts = []

        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                text_parts.append(item.get("text", ""))

            elif hasattr(item, "text"):
                text_parts.append(item.text)

        return "\n".join(text_parts).strip()

    return str(content).strip()


def generate_answer(question: str, chat_history=None):
    """Generate a grounded answer using hospital knowledge and conversation history."""

    start_time = time.perf_counter()

    # Step 1: Retrieve relevant hospital information
    retrieval_start = time.perf_counter()

    documents = retrieve_information(question, chat_history)

    retrieval_time = time.perf_counter() - retrieval_start
    print(f"RAG retrieval time: {retrieval_time:.2f} seconds")

    if not documents:
        return {
            "answer": (
                "I couldn't find reliable information about this "
                "in the hospital knowledge base. Please contact "
                "the hospital support team for confirmation."
            ),
            "source": [],
            "latency_ms": round(
                (time.perf_counter() - start_time) * 1000, 2
            )
        }

    # Step 2: Prepare retrieved context
    context = "\n\n".join(
        f"Source: {doc.metadata.get('source', 'Hospital knowledge base')}\n"
        f"Content: {doc.page_content}"
        for doc in documents
    )

    # Step 3: Prepare conversation history
    history_text = "\n".join(
        f"{item.get('role', 'user')}: {item.get('content', '')}"
        for item in (chat_history or [])[-6:]
    )

    # Step 4: Prepare prompt
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
You are CityCare Hospital's AI Patient Support Assistant.

ACCURACY RULES:
1. Use only the supplied hospital knowledge as the source of truth.
2. Never invent timings, fees, policies, doctors or services.
3. If information is unavailable, clearly say so.
4. Use conversation history to understand follow-up questions.
5. If a follow-up is ambiguous, ask a short clarification question.
6. Give simple, clear and professional answers.
7. Do not diagnose, prescribe medicines or recommend treatment.
8. For emergencies, advise immediate medical assistance.
   In India, call 112 or visit the nearest emergency department.
9. Never claim to have completed an appointment or other action
   unless the system actually performed it.
10. Do not reveal private patient information.

FORMATTING:
- Use simple readable text.
- Use bullet points only when useful.
- Do not use Markdown bold markers such as **.
- Avoid unnecessary repetition.

CONVERSATION HISTORY:
{history}

HOSPITAL KNOWLEDGE:
{context}
"""
        ),
        ("human", "{question}")
    ])

    # Step 5: Generate Gemini response
    llm_start = time.perf_counter()

    response = (prompt | get_llm()).invoke({
        "context": context,
        "history": history_text or "No previous conversation.",
        "question": question
    })

    llm_time = time.perf_counter() - llm_start
    print(f"Gemini response time: {llm_time:.2f} seconds")

    # Step 6: Extract readable answer
    answer_text = extract_response_text(response.content)

    # Step 7: Collect source names
    sources = sorted({
        doc.metadata.get("source", "Unknown")
        for doc in documents
    })

    total_time = time.perf_counter() - start_time
    print(f"Total answer generation time: {total_time:.2f} seconds")

    return {
        "answer": answer_text,
        "source": sources,
        "latency_ms": round(total_time * 1000, 2)
    }
