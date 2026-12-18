import ollama

# -----------------------------
# INITIAL QUESTION GENERATION
# -----------------------------

def generate_question(resume_text):

    resume_text = resume_text[:2500]

    prompt = f"""
You are a technical interviewer.

Based on this resume generate:

1. 5 Technical Questions
2. 5 Behavioral Questions
3. 5 Situational Questions

Resume:
{resume_text}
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


# -----------------------------
# FOLLOW-UP QUESTION GENERATION
# -----------------------------

def generate_followup_question(previous_question, user_answer):

    prompt = f"""
You are a technical interviewer.

Previous Question:
{previous_question}

Candidate Answer:
{user_answer}

Analyze the answer and ask ONE intelligent follow-up question.

Rules:
- If answer is weak, ask a clarification question.
- If answer is strong, ask a deeper technical question.
- Return only the follow-up question.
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