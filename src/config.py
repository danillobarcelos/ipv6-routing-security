import os
from dotenv import load_dotenv

load_dotenv()

MANRS_API_KEY = os.getenv("MANRS_API_KEY")
MANRS_BASE_URL = "https://observatory.manrs.org/api/v2"