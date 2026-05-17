import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("❌ OPENAI_API_KEY not found. Please set it in your .env file.")

MODEL_NAME = "gpt-4o-mini"
MAX_NUM_RESULTS = 5
VECTOR_STORE_NAME = "Project Omega KB"