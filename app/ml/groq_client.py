import os
from groq import Groq
from app.core.config import Settings

client = Groq(
    api_key=Settings.GROQ_API
)


def call_groq(text):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": text,
            }
        ],
        model=Settings.MODEL_NAME,
    )


def call_groq_video(text):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": text,
            }
        ],
        model=Settings.MODEL_NAME,
    )
