from groq import Groq

client = Groq(api_key="")


def generate_learning_material(topic: str, language: str):
    prompt = f""" Explain "{topic}" in simple {language}.
    Include definition, explanation, example."""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


def generate_practice_questions(topic: str):
    prompt = f"""Create 5 practice questions for "{topic}".Questions only."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
