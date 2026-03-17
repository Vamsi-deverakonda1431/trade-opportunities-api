import requests

def fetch_market_news(sector: str):
    try:
        url = f"https://duckduckgo.com/?q={sector}+India+market+news&format=json"
        response = requests.get(url)
        
        if response.status_code == 200:
            return response.text[:1000]  # limit data
        else:
            return "No relevant data found"
    except Exception as e:
        return f"Error fetching data: {str(e)}"