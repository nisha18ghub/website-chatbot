import requests
from bs4 import BeautifulSoup

def crawl_website(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except Exception:
        return None

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unwanted sections
    for tag in soup(["nav", "footer", "header", "script", "style", "aside"]):
        tag.decompose()

    text = soup.get_text(separator=" ")
    text = " ".join(text.split())

    title = soup.title.string if soup.title else "No Title"

    return {
        "url": url,
        "title": title,
        "content": text
    }
