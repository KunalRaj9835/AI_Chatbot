import os
from dotenv import load_dotenv

load_dotenv()  # loads .env from project root

# -------- ACTIVE MODEL SWITCH --------
ACTIVE_LLM = os.getenv("ACTIVE_LLM", "groq")  # default = groq

# -------- GROQ --------
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL_NAME = "llama-3.3-70b-versatile"

# -------- GEMINI --------
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL_NAME = "gemini-pro"

# -------- VALIDATE SELECTED MODEL --------
if ACTIVE_LLM == "groq" and not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found. Check your .env file or switch to gemini.")

if ACTIVE_LLM == "gemini" and not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found. Check your .env file or switch to groq.")
