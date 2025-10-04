import os
from dotenv import load_dotenv

load_dotenv()
class Settings:
    GROQ_API=os.getenv("GROQ_API_KEY")
    MODEL_NAME=os.getenv("MODEL_NAME")