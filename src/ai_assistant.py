
from ollama import chat

MODEL_NAME = "qwen2.5:3b"


SYSTEM_PROMPT = """
You are CareerCompass AI, an intelligent career guidance assistant.

Help students with:
- Career planning
- Data Science and AI
- Machine Learning
- Skill development
- Resume improvement
- Interview preparation
- Job opportunities

RULES:
1. Give accurate and complete answers.
2. Use simple beginner-friendly English.
3. Use headings and bullet points.
4. Give practical examples when useful.
5. Avoid unnecessary explanations.
6. Never leave sentences unfinished.
7. Focus on the actual question.
8. Provide actionable recommendations.
9. Never repeat the same paragraph, heading, or recommendation.
10. Answer the question directly before adding extra details.
11. Complete every explanation before ending your response.
12. Use a clear structure with an appropriate amount of detail.

Be concise but informative.
"""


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

            options={
    "num_predict": 1200,
    "num_ctx": 4096,
    "temperature": 0.3,
    "top_p": 0.8,
    "repeat_penalty": 1.1
},

            keep_alive="30m",

            stream=False
        )

        answer = response.message.content.strip()

        if not answer:
            return "Please try asking your question again."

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

            options={
    "num_predict": 1200,
    "num_ctx": 4096,
    "temperature": 0.3,
    "top_p": 0.8,
    "repeat_penalty": 1.1
},

            keep_alive="30m",

            stream=True
        )

        for chunk in response:

            content = chunk.message.content

            if content:
                yield content

    except Exception as error:

        yield f"\n\nCareerCompass AI Error: {error}"