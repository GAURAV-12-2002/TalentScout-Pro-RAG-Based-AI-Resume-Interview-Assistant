import ollama

def evaluate_answer(question, answer):

    prompt = f"""
You are an expert technical interviewer.

Interview Question:
{question}

Candidate Answer:
{answer}

Evaluate the candidate on:

1. Technical Accuracy (0-10)
2. Communication Skills (0-10)
3. Confidence (0-10)
4. Depth of Knowledge (0-10)
5. Problem Solving Ability (0-10)

Provide output in the following format:

Overall Score: x/10

Technical Accuracy: x/10
Communication Skills: x/10
Confidence: x/10
Depth of Knowledge: x/10
Problem Solving Ability: x/10

Strengths:
- point 1
- point 2

Weaknesses:
- point 1
- point 2

Topics To Improve:
- topic 1
- topic 2

Final Feedback:
- short interview feedback
"""

    response = ollama.chat(
        model="llama3:latest",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]