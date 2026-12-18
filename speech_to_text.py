'''import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("models/gemini-1.5-pro")

def transcribe_audio(audio_file):

    prompt = """
    Convert this audio into accurate text transcription.
    """

    response = model.generate_content(
        [
            prompt,
            {
                "mime_type": audio_file.type,
                "data": audio_file.read()
            }
        ]
    )

    return response.text'''

def transcribe_audio(audio_file):

    return """
Speech-to-text is currently disabled.

To enable voice transcription later, use:
- Faster-Whisper (recommended)
- OpenAI Whisper
- Vosk
"""