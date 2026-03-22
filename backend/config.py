import os
from dotenv import load_dotenv

load_dotenv()

# Load safely from the .env file instead of hardcoding
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

DB_PATH = "data.db"
DATA_DIR = "../data"
