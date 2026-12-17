from ollama import chat

MODEL_NAME = "qwen2.5:3b"

SYSTEM_PROMPT = """
You are CareerCompass AI, an intelligent career guidance assistant.

Your responsibilities:
- Career planning
- Data Science and AI
- Machine Learning
- Skill development
- Resume improvement
- Interview preparation
- Job opportunities

RULES:

1. Answer the actual question directly.
2. Use simple beginner-friendly English.
3. Provide complete explanations.
4. Use headings and bullet points.
5. Include practical examples when useful.
6. Never repeat paragraphs or recommendations.
7. Never invent student qualifications.
8. Respect the student's available study time.
9. Explain technical concepts step by step.
10. Finish every section before moving to the next.
11. Never intentionally stop in the middle of a sentence.
12. End with a meaningful conclusion when appropriate.

For learning roadmaps:
- Divide learning into realistic phases.
- Include weekly objectives.
- Include practical exercises.
- Include projects.
- Include expected outcomes.
- Consider the student's current experience level.

Be accurate, practical and informative.
"""


OPTIONS = {
    "num_predict": 2048,
    "num_ctx": 4096,
    "temperature": 0.3,
    "top_p": 0.8,
    "repeat_penalty": 1.15
}


def generate_career_guidance(prompt):

    if not prompt or not prompt.strip():
        return "Please enter a question."

    try:

        response = chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options=OPTIONS,
            keep_alive="30m",
            stream=False
        )

        answer = response.message.content.strip()

        if not answer:
            return "Please try asking your question again."

        if response.done_reason == "length":
            answer += (
                "\n\n*Note: The response reached the model's "
                "output limit. Ask me to continue for the remaining details.*"
            )

        return answer

    except Exception as error:

        return f"CareerCompass AI Error: {error}"


def stream_career_guidance(prompt):

    if not prompt or not prompt.strip():
        yield "Please enter a question."
        return

    try:

        response = chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options=OPTIONS,
            keep_alive="30m",
            stream=True
        )

        for chunk in response:

            content = chunk.message.content

            if content:
                yield content

            if chunk.done and chunk.done_reason == "length":
                yield (
                    "\n\n*Note: The response reached the model's "
                    "output limit. Ask me to continue for the remaining details.*"
                )

    except Exception as error:

        yield f"\n\nCareerCompass AI Error: {error}"