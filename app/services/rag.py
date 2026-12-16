
from functools import lru_cache
from pathlib import Path
import shutil

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

from app.config import GEMINI_API_KEY

PROJECT_ROOT = Path(__file__).resolve().parents[2]
KNOWLEDGE_BASE_DIR = PROJECT_ROOT / "app" / "knowledge_base"
VECTOR_DB_DIR = PROJECT_ROOT / "data" / "chroma_db"
COLLECTION_NAME = "healthcare_knowledge"


def load_documents():
    """Load hospital knowledge-base text files."""

    documents = []

    for file_path in sorted(KNOWLEDGE_BASE_DIR.glob("*.txt")):
        loader = TextLoader(str(file_path), encoding="utf-8")
        loaded_docs = loader.load()

        for document in loaded_docs:
            document.metadata["source"] = file_path.name

        documents.extend(loaded_docs)

    if not documents:
        raise ValueError(
            f"No .txt knowledge documents found in {KNOWLEDGE_BASE_DIR}"
        )

    return documents


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=120
    )

    return splitter.split_documents(documents)


@lru_cache(maxsize=1)
def get_embeddings():
    """Create one Gemini embedding client."""

    if not GEMINI_API_KEY:
        raise RuntimeError(
            "GEMINI_API_KEY is missing. Add it to the project .env file."
        )

    return GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=GEMINI_API_KEY,
        vertexai=False
    )


@lru_cache(maxsize=1)
def get_vector_store():
    """Open Chroma and seed it when the collection is empty."""

    VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=str(VECTOR_DB_DIR)
    )

    if vector_store._collection.count() == 0:
        chunks = split_documents(load_documents())
        vector_store.add_documents(chunks)

    return vector_store


def build_retrieval_query(question: str, chat_history=None):
    """Add previous user questions to clarify follow-up queries."""

    if not chat_history:
        return question

    previous_questions = [
        item.get("content", "")
        for item in chat_history
        if item.get("role") == "user"
    ]

    previous_questions = previous_questions[-2:]

    if not previous_questions:
        return question

    return (
        "Previous user questions: "
        + " ".join(previous_questions)
        + "\nCurrent question: "
        + question
    )


def retrieve_information(question: str, chat_history=None):
    """Retrieve relevant hospital information from Chroma."""

    retrieval_query = build_retrieval_query(
        question,
        chat_history
    )

    return get_vector_store().similarity_search(
        retrieval_query,
        k=4
    )


def rebuild_knowledge_base():
    """Manually rebuild Chroma after updating knowledge files."""

    get_vector_store.cache_clear()
    get_embeddings.cache_clear()

    if VECTOR_DB_DIR.exists():
        shutil.rmtree(VECTOR_DB_DIR)

    return get_vector_store()
