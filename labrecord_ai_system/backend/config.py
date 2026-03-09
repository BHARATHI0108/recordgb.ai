import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

STORAGE_PATH = os.getenv("STORAGE_PATH", "storage")

PAYMENT_SECRET = os.getenv("PAYMENT_SECRET")