import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv(Path(__file__).with_name(".env"))

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"],
    http_options={"timeout": 60000, "retry_options": {"attempts": 1}},
)
