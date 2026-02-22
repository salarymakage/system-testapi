import os
from dotenv import load_dotenv

load_dotenv()

STATIC_EMAIL = os.getenv("STATIC_EMAIL")
STATIC_PASSWORD = os.getenv("STATIC_PASSWORD")
STATIC_USERNAME = os.getenv("STATIC_USERNAME")