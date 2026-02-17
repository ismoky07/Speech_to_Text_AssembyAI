import assemblyai as aai
import os
from fpdf import FPDF
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.mistral import MistralChat

load_dotenv()

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
ASSEMBLY_API_KEY = os.getenv("ASSEMBLY_API_KEY")

class AudioAgent:
    def __init__(self):
        """Initialise l'agent avec les clés API"""
        aai.settings.api_key = ASSEMBLY_API_KEY

        self.summarizer = Agent(
            model=MistralChat(id="mistral-large-latest",api_key=MISTRAL_API_KEY),
            description="You are an expert transcription assistant.",
            instructions=[
                "You receive audio transcripts and produce clear, concise summaries.",
                "Focus on the key points and main ideas.",
                "Respond in the same language as the transcript.",
            ],
            markdown=True,
        )

        self.explainer = Agent(
            model=MistralChat(id="mistral-large-latest", api_key=MISTRAL_API_KEY),
            description="You are an expert transcription assistant.",
            instructions=[
                "You receive audio transcripts and explain them in detail.",
                "Break down complex ideas and provide thorough explanations.",
                "Respond in the same language as the transcript.",
            ],
            markdown=True,
        )

    def transcribe_audio(self, audio_file_path):
        """Transcrit un fichier audio avec AssemblyAI"""
        config = aai.TranscriptionConfig(speech_models=["universal-3-pro", "universal-2"], language_detection=True)
        transcript = aai.Transcriber(config=config).transcribe(audio_file_path)
        return transcript

    def create_transcript_pdf(self, transcript_text):
        """Crée un PDF de la transcription"""
        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.set_font("Arial", size=12)
        pdf.multi_cell(0, 10, transcript_text)
        pdf.output("transcript.pdf")
        return "transcript.pdf"

    def create_gpt_pdf(self, gpt_output):
        """Crée un PDF de la sortie de l'agent"""
        pdf_gpt = FPDF()
        pdf_gpt.add_page()
        pdf_gpt.set_auto_page_break(auto=True, margin=15)
        pdf_gpt.set_font("Arial", size=12)
        pdf_gpt.multi_cell(0, 10, gpt_output)
        pdf_gpt.output("gpt_output.pdf")
        return "gpt_output.pdf"
