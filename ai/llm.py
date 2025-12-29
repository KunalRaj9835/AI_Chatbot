from config.settings import (
    ACTIVE_LLM,
    GROQ_API_KEY,
    GROQ_MODEL_NAME,
    GEMINI_API_KEY,
    GEMINI_MODEL_NAME
)

# -------- GROQ SETUP --------
groq_client = None
if GROQ_API_KEY:
    from groq import Groq
    groq_client = Groq(api_key=GROQ_API_KEY)

def call_groq(messages):
    if not groq_client:
        return "Groq API not configured. Please add GROQ_API_KEY to your .env file."
    try:
        response = groq_client.chat.completions.create(
            model=GROQ_MODEL_NAME,
            messages=messages
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error calling Groq API: {str(e)}"


# -------- GEMINI SETUP --------
gemini_model = None
if GEMINI_API_KEY:
    import google.generativeai as genai
    genai.configure(api_key=GEMINI_API_KEY)
    gemini_model = genai.GenerativeModel(GEMINI_MODEL_NAME)

def call_gemini(messages):
    if not gemini_model:
        return "Gemini API not configured. Please add GEMINI_API_KEY to your .env file."
    try:
        # Convert chat messages to a single prompt
        prompt = ""
        for msg in messages:
            role = "User" if msg['role'] == 'user' else "Assistant"
            if msg['role'] == 'system':
                role = "System"
            prompt += f"{role}: {msg['content']}\n"
        prompt += "Assistant:"

        response = gemini_model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error calling Gemini API: {str(e)}"


# -------- MAIN SWITCH --------
def call_llm(messages):
    if ACTIVE_LLM == "groq":
        return call_groq(messages)
    elif ACTIVE_LLM == "gemini":
        return call_gemini(messages)
    else:
        return "Invalid ACTIVE_LLM setting. Use 'groq' or 'gemini'."
