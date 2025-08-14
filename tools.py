from duckduckgo_search import DDGS
from bs4 import BeautifulSoup
import requests
import time

def is_web_query(text):
    keywords = ["today", "now", "latest", "news", "current", "live", "price", "weather"]
    return any(k in text.lower() for k in keywords)

def search_duckduckgo(query, max_results=3):
    retries = 3
    for attempt in range(retries):
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=max_results))
                if results:
                    first = results[0]
                    return first["body"], first["href"]
                else:
                    return "No results found.", None
        except Exception as e:
            print(f"[DuckDuckGo Error] {e}")
            if attempt < retries - 1:
                time.sleep(2 ** attempt)  # exponential backoff
            else:
                return "Search failed due to rate limiting.", None

def scrape_webpage(url):
    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")
        return soup.get_text()[:1000]
    except Exception as e:
        return f"Error scraping: {e}"
 