import os
from dotenv import load_dotenv

load_dotenv()

MANRS_API_KEY = os.getenv("MANRS_API_KEY")
MANRS_BASE_URL = "https://observatory.manrs.org/api/v2"

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(RAIZ, "data", "raw")

PROCESSED_DIR = os.path.join(RAIZ, "data", "processed")