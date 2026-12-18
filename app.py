import streamlit as st
from resume_parser import extract_text_from_pdf
from question_generator import (
    generate_question,
    generate_followup_question
)
from speech_to_text import transcribe_audio
from interview_evaluator import evaluate_answer

st.set_page_config(
    page_title="TalentScout Pro",
    layout="centered"
)

st.title("TalentScout Pro - AI-Powered Interview Assistant")

# -----------------------------
# RESUME UPLOAD SECTION
# -----------------------------

uploaded_resume = st.file_uploader(
    "Upload Candidate's Resume (PDF)",
    type=["pdf"]
)

if uploaded_resume is not None:

    resume_text = extract_text_from_pdf(uploaded_resume)

    st.success("Resume uploaded and processed successfully!")

    # Generate questions only once
    if "generated_questions" not in st.session_state:

        with st.spinner("Generating Interview Questions..."):

            st.session_state.generated_questions = generate_question(
                resume_text
            )

    st.subheader("Generated Interview Questions")

    st.write(st.session_state.generated_questions)

# -----------------------------

st.subheader("Candidate's Response")

previous_question = st.text_input(
    "Enter Current Interview Question"
)

user_answer = st.text_area(
    "Type Your Answer"
)

if st.button("Generate Follow-up Question"):

    if previous_question and user_answer:

        with st.spinner("Generating Follow-up Question..."):

            followup = generate_followup_question(
                previous_question,
                user_answer
            )

        st.subheader("Follow-up Question")

        st.write(followup)

    else:
        st.warning("Please enter both question and answer.")

# -----------------------------
# ANSWER EVALUATION SECTION
# -----------------------------

if st.button("Evaluate My Answer"):

    if previous_question and user_answer:

        with st.spinner("Evaluating Answer..."):

            evaluation = evaluate_answer(
                previous_question,
                user_answer
            )

        st.subheader("Answer Evaluation")

        st.write(evaluation)

    else:
        st.warning("Please enter both question and answer.")

# -----------------------------
# AUDIO INTERVIEW SECTION
# -----------------------------

st.subheader("Voice Answer")

audio_file = st.file_uploader(
    "Upload Audio Response",
    type=["mp3", "wav", "m4a"]
)

if audio_file is not None:

    st.audio(audio_file)

    if st.button("Transcribe Audio"):

        try:

            transcript = transcribe_audio(audio_file)

            st.subheader("Transcribed Answer")

            st.write(transcript)

            followup_audio = generate_followup_question(
                previous_question,
                transcript
            )

            st.subheader("Follow-up Question From Voice Answer")

            st.write(followup_audio)

            evaluation_audio = evaluate_answer(
                previous_question,
                transcript
            )

            st.subheader("Evaluation Of Voice Answer")

            st.write(evaluation_audio)

        except Exception as e:

            st.error(f"Error: {str(e)}")