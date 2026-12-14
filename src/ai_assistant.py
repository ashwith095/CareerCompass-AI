
from ollama import chat

MODEL_NAME = "qwen2.5:3b"


def generate_career_guidance(prompt):

    if not prompt or not prompt.strip():
        return "Please enter a question."

    system_prompt = """
    You are CareerCompass AI, a helpful career guidance assistant.

    Help students with:
    - Career planning
    - Data Science and AI
    - Skill development
    - Resume improvement
    - Interview preparation

    Give simple, practical and beginner-friendly answers.
    Use headings and bullet points when useful.
    Keep answers concise unless the user requests details.
    Recommend free learning resources when possible.
    """

    try:
        response = chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "num_predict": 250,
                "temperature": 0.3
            }
        )

        return response.message.content.strip()

    except Exception as error:
        return f"CareerCompass AI Error: {error}"
