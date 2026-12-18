# TalentScout Pro -- AI-Powered Interview Assistant

TalentScout Pro is a Streamlit-based AI interview assistant that helps
candidates practice interviews using resume-based question generation,
intelligent follow-up questions, and structured answer evaluation. It
uses the Llama 3 model through Ollama.

## Features

-   **Resume parsing:** Upload a candidate resume in PDF format; text is
    extracted using PDFPlumber.
-   **Personalized interview questions:** Generate 5 technical, 5
    behavioral, and 5 situational questions based on resume content.
-   **Follow-up questions:** Generate one follow-up question based on
    the current interview question and candidate answer.
-   **Answer evaluation:** Assess responses across:
    -   Technical Accuracy
    -   Communication Skills
    -   Confidence
    -   Depth of Knowledge
    -   Problem-Solving Ability
-   **Structured feedback:** Receive an overall score, strengths,
    weaknesses, topics to improve, and final feedback.
-   **Audio response interface:** Upload MP3, WAV, or M4A responses for
    playback and transcription workflow.

> **Note:** Speech-to-text is currently disabled in `speech_to_text.py`.
> The interface is present, but transcription needs to be implemented
> using a service such as Faster-Whisper, OpenAI Whisper, or Vosk.

## Tech Stack

-   Python
-   Streamlit
-   Ollama
-   Llama 3 (`llama3:latest`)
-   PDFPlumber

## Project Structure

``` text
TalentScout-Pro/
├── app.py
├── resume_parser.py
├── question_generator.py
├── interview_evaluator.py
├── speech_to_text.py
├── .env
└── README.md
```

## Requirements

-   Python 3.10 or newer
-   [Ollama](https://ollama.com/) installed and running
-   Llama 3 model downloaded in Ollama

## Installation and Setup

### 1. Clone the repository

``` bash
git clone https://github.com/<your-username>/<your-repository>.git
cd <your-repository>
```

Replace the placeholders with your GitHub username and repository name.

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

``` powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**

``` bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install streamlit ollama pdfplumber python-dotenv
```

### 4. Install and run the Llama 3 model

Make sure Ollama is installed and running, then execute:

``` bash
ollama pull llama3
```

### 5. Run the application

From the project directory:

``` bash
streamlit run app.py
```

The application will open in your browser. Upload a PDF resume to
generate interview questions.

## How to Use

1.  Launch the Streamlit application.
2.  Upload a candidate resume in PDF format.
3.  Review the generated technical, behavioral, and situational
    questions.
4.  Enter an interview question and candidate answer.
5.  Generate a follow-up question or evaluate the answer.
6.  Review the evaluation scores and feedback.
7.  Use the audio response section to upload an audio file.
    Transcription is not currently enabled.

## Evaluation Criteria

The answer evaluator provides scores from 0 to 10 for:

  Criterion                 Description
  ------------------------- ------------------------------------------
  Technical Accuracy        Correctness of the candidate's answer
  Communication Skills      Clarity and organization of the response
  Confidence                Perceived confidence in the response
  Depth of Knowledge        Understanding and detail demonstrated
  Problem-Solving Ability   Reasoning and approach to the question

## Configuration and Security

-   The current question-generation and evaluation modules use Ollama
    locally.
-   Never commit API keys, credentials, or sensitive candidate resumes
    to GitHub.
-   Keep `.env` out of version control. Add it to `.gitignore`.
-   If enabling a cloud transcription service or API integration, store
    credentials as environment variables.

Example `.gitignore`:

``` gitignore
.env
venv/
__pycache__/
*.pyc
```

## Future Improvements

-   Enable speech-to-text transcription.
-   Add spoken interview questions and real-time voice interaction.
-   Store interview sessions and candidate results securely.
-   Add resume-to-job-description matching.
-   Improve evaluation consistency and provide downloadable reports.

## Disclaimer

TalentScout Pro is a practice and assistance tool. AI-generated
questions, scores, and feedback may be inaccurate and should not be
treated as the sole basis for hiring decisions.

## Author

Developed as a personal project to explore Generative AI, LLM
integration, resume parsing, and automated interview assistance.
