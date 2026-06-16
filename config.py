import os
from dotenv import load_dotenv

load_dotenv()

CHATBOT_NAME = "Therapeutic Companion"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")