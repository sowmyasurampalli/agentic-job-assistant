import os
from dotenv import load_dotenv

# Load variables from .env file in project root
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "llama3-70b-8192")

DATA_DIR = "data"
DB_PATH = "db/applications.db"

# Fail fast if key is missing
if not GROQ_API_KEY:
    raise RuntimeError("❌ GROQ_API_KEY not found in .env file. Make sure .env is in project root.")
