from fastapi import APIRouter, Depends
from app.core.security import verify_api_key
from app.services.search import fetch_market_news
from app.services.ai_analysis import analyze_data
from app.services.report import generate_markdown

router = APIRouter()

@router.get("/analyze/{sector}")
def analyze_sector(sector: str, auth=Depends(verify_api_key)):
    
    data = fetch_market_news(sector)
    analysis = analyze_data(sector, data)
    report = generate_markdown(sector, analysis)

    return {"report": report}