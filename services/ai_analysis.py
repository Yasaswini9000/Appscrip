import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

async def analyze_data_with_gemini(sector: str, market_data: str) -> str:
    """
    Analyzes market data with Gemini and generates a structured report.
    """
    model = genai.GenerativeModel('gemini-pro')
    prompt = f"""
    Generate a structured market analysis report for the {sector} sector in India.
    The report should be in markdown format.
    Include the following sections:
    - Market Overview
    - Key Growth Drivers
    - Investment Opportunities
    - Potential Risks
    - Conclusion

    Use the following market data to inform your analysis:
    {market_data}
    """
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"Error during Gemini API call: {e}")
        return None