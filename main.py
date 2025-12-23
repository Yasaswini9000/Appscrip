from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.security import APIKeyHeader
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from services.data_collection import fetch_market_data
from services.ai_analysis import analyze_data_with_gemini
import markdown
import os
from dotenv import load_dotenv

load_dotenv()

# Rate limiting
limiter = Limiter(key_func=get_remote_address)
app = FastAPI()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Security
API_KEY = os.getenv("API_KEY")
api_key_header = APIKeyHeader(name="X-API-Key")

def get_api_key(api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Could not validate credentials")
    return api_key

@app.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_sector(request: Request, sector: str, api_key: str = Depends(get_api_key)):
    # Data collection
    market_data = await fetch_market_data(sector)
    if not market_data:
        raise HTTPException(status_code=500, detail="Failed to fetch market data")

    # AI analysis
    analysis_report = await analyze_data_with_gemini(sector, market_data)
    if not analysis_report:
        raise HTTPException(status_code=500, detail="Failed to analyze data with Gemini")

    # Convert markdown to HTML for better presentation if needed, or return as is
    # html_content = markdown.markdown(analysis_report)
    return {"report": analysis_report}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)