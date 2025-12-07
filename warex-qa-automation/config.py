import os
from dotenv import load_dotenv

load_dotenv()
VALID_EMAIL = os.getenv("VALID_EMAIL")
VALID_PASSWORD = os.getenv("VALID_PASSWORD")
BASE_URL = os.getenv("BASE_URL", "https://warex.ai")