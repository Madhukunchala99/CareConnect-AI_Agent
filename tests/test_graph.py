
from unittest.mock import patch

from app.agents.graph import healthcare_graph


def create_input(question):
    return {
        "session_id": "test001",
        "question": question,
        "category": "",
        "priority": "",
        "context": None,
        "answer": "",
        "sources": [],
        "escalated": False,
        "chat_history": []
    }


def test_normal_question():
    with patch(
        "app.agents.graph.generate_answer"
    ) as mock_answer:

        mock_answer.return_value = {
            "answer": "OPD is open Monday to Saturday.",
            "source": ["hospital_info.txt"],
            "latency_ms": 100
        }

        result = healthcare_graph.invoke(
            create_input("What are the hospital timings?")
        )

        assert result["priority"] == "normal"
        assert result["category"] == "hospital_information"
        assert result["answer"] == "OPD is open Monday to Saturday."
        assert result["escalated"] is False


def test_emergency_question():
    with patch(
        "app.agents.graph.generate_answer"
    ) as mock_answer:

        result = healthcare_graph.invoke(
            create_input(
                "I have severe chest pain and difficulty breathing"
            )
        )

        assert result["priority"] == "emergency"
        assert result["escalated"] is True
        assert "112" in result["answer"]

        mock_answer.assert_not_called()


def test_appointment_question():
    with patch(
        "app.agents.graph.generate_answer"
    ) as mock_answer:

        mock_answer.return_value = {
            "answer": "Please contact hospital support for appointments.",
            "source": ["appointment_policy.txt"],
            "latency_ms": 100
        }

        result = healthcare_graph.invoke(
            create_input("How can I book an appointment?")
        )

        assert result["category"] == "appointment"
        assert result["priority"] == "normal"
        mock_answer.assert_called_once()


def test_billing_question():
    with patch(
        "app.agents.graph.generate_answer"
    ) as mock_answer:

        mock_answer.return_value = {
            "answer": "Please check the billing policy.",
            "source": ["billing_faq.txt"],
            "latency_ms": 100
        }

        result = healthcare_graph.invoke(
            create_input("How can I pay my hospital bill?")
        )

        assert result["category"] == "billing"
        assert result["priority"] == "normal"
        mock_answer.assert_called_once()
