import os
from dotenv import load_dotenv
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017")
MONGO_DB  = os.getenv("MONGO_DB", "infrastructure")
API_PORT  = int(os.getenv("API_PORT", "8080"))
AUTH_TOKEN = os.getenv("API_AUTH_TOKEN", "change-me")

