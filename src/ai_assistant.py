import os
import streamlit as st
from groq import Groq
from ollama import chat

MODEL_NAME = "qwen2.5:3b"
GROQ_MODEL = "openai/gpt-oss-20b"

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


def get_groq_api_key():
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("GROQ_API_KEY")


def generate_career_guidance(prompt):
    if not prompt or not prompt.strip():
        return "Please enter a question."

    api_key = get_groq_api_key()

    try:
        if api_key:
            client = Groq(api_key=api_key)

            response = client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_completion_tokens=2048
            )

            content = response.choices[0].message.content or ""
            return content.strip() or "Please try asking your question again."

        response = chat(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            options=OPTIONS,
            keep_alive="30m",
            stream=False
        )

        content = response.message.content or ""
        return content.strip() or "Please try asking your question again."

    except Exception as e:
        return f"CareerCompass AI Error: {str(e)}"


def stream_career_guidance(prompt):
    if not prompt or not prompt.strip():
        yield "Please enter a question."
        return

    api_key = get_groq_api_key()

    try:
        if api_key:
            client = Groq(api_key=api_key)

            response = client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_completion_tokens=2048,
                stream=True
            )

            for chunk in response:
                content = chunk.choices[0].delta.content
                if content:
                    yield content

        else:
            response = chat(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                options=OPTIONS,
                keep_alive="30m",
                stream=True
            )

            for chunk in response:
                content = chunk.message.content
                if content:
                    yield content
    except Exception:
        yield (
            "\n\nCareerCompass AI is temporarily unavailable. "
            "Please try again later."
        )