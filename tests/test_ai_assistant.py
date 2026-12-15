from unittest.mock import patch, MagicMock

from src.ai_assistant import (
    generate_career_guidance,
    MODEL_NAME
)


def test_empty_prompt():
    result = generate_career_guidance("")

    assert result == "Please enter a question."


def test_whitespace_prompt():
    result = generate_career_guidance("   ")

    assert result == "Please enter a question."


@patch("src.ai_assistant.chat")
def test_successful_ai_response(mock_chat):

    mock_response = MagicMock()
    mock_response.message.content = "Learn Python and SQL."

    mock_chat.return_value = mock_response

    result = generate_career_guidance(
        "How do I become a Data Analyst?"
    )

    assert result == "Learn Python and SQL."
    mock_chat.assert_called_once()


@patch("src.ai_assistant.chat")
def test_correct_model_is_used(mock_chat):

    mock_response = MagicMock()
    mock_response.message.content = "Career guidance."

    mock_chat.return_value = mock_response

    generate_career_guidance("Suggest a career.")

    assert mock_chat.call_args.kwargs["model"] == MODEL_NAME


@patch("src.ai_assistant.chat")
def test_system_and_user_messages(mock_chat):

    mock_response = MagicMock()
    mock_response.message.content = "Test response."

    mock_chat.return_value = mock_response

    generate_career_guidance("Explain Data Science.")

    messages = mock_chat.call_args.kwargs["messages"]

    assert messages[0]["role"] == "system"
    assert messages[1]["role"] == "user"
    assert "Data Science" in messages[1]["content"]


@patch("src.ai_assistant.chat")
def test_ollama_connection_error(mock_chat):

    mock_chat.side_effect = Exception(
        "Connection refused"
    )

    result = generate_career_guidance(
        "Suggest a career."
    )

    assert "CareerCompass AI Error" in result
    assert "Connection refused" in result


@patch("src.ai_assistant.chat")
def test_empty_ai_response(mock_chat):

    mock_response = MagicMock()
    mock_response.message.content = "   "

    mock_chat.return_value = mock_response

    result = generate_career_guidance(
        "Suggest a career."
    )

    assert result == ""


@patch("src.ai_assistant.chat")
def test_ai_generation_failure(mock_chat):

    mock_chat.side_effect = RuntimeError(
        "Model unavailable"
    )

    result = generate_career_guidance(
        "Help me prepare for interviews."
    )

    assert "CareerCompass AI Error" in result
    assert "Model unavailable" in result