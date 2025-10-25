import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "YOUR_OPENAI_API_KEY")
EXTERNAL_API = os.getenv("EXTERNAL_API", "http://localhost:5000/receive-insights")
