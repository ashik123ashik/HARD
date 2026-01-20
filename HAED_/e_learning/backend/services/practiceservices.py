from groq import Groq

client = Groq(api_key="")

def evaluate_practice_answers(topic: str, questions: list, user_answers: list):
    """Evaluates user answers using AI and returns score + feedback"""

    prompt = f"""Topic: {topic}

    Evaluate the following practice answers.
    Give marks out of {len(questions)}.
    Also give short feedback for each answer.Questions and User Answers:"""

    for i in range(len(questions)):
        prompt += f"""Q{i+1}: {questions[i]} User Answer: {user_answers[i]}"""

    prompt += """Respond in STRICT JSON format:{"score": number,"feedback": ["feedback for answer 1","feedback for answer 2"]}"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
