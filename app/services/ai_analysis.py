import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load env
load_dotenv()

# DEBUG (keep this)
api_key = os.getenv("GEMINI_API_KEY")
print("Loaded API KEY:", api_key)

# Configure Gemini
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-pro")

def analyze_data(sector: str, data: str):
    prompt = f"""
    Analyze the Indian {sector} sector.

    Data:
    {data}

    Provide:
    - Trends
    - Opportunities
    - Risks
    """

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"AI Error: {str(e)}"