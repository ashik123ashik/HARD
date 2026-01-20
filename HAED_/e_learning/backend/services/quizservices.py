from groq import Groq

client = Groq(api_key="")


def generate_quiz(topic: str):
    prompt = f"""Create 5 MCQs on "{topic}".

    FORMAT:
    Q1|Question
    A|Option
    B|Option
    C|Option
    D|Option
    ANSWER|A
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    quiz = []
    current = {}

    content = response.choices[0].message.content
    lines = content.split("\n")

    for line in lines:
        if "|" not in line:
            continue

        index = line.find("|")
        key = line[:index]
        value = line[index + 1:]

        if key.startswith("Q"):
            if current:
                quiz.append(current)
            current = {
                "question": value,
                "options": {}
            }

        elif key in {"A", "B", "C", "D"}:
            current["options"][key] = value

        elif key == "ANSWER":
            current["answer"] = value

    if current:
        quiz.append(current)

    return quiz
