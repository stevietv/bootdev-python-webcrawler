from urllib.parse import urlsplit
from bs4 import BeautifulSoup
def normalize_url(input_url: str) -> str:
    url = urlsplit(input_url)
    normalized_url = url.hostname + url.path.rstrip("/")
    return normalized_url.lower()

def get_heading_from_html(html):
    soup = BeautifulSoup(html, "html.parser")
    h1 = soup.find("h1")
    if h1:
        return h1.get_text(strip=True)
    h2 = soup.find("h2")
    if h2:
        return h2.get_text(strip=True)
    return ""

def get_first_paragraph_from_html(html):
    soup = BeautifulSoup(html, "html.parser")
    p = soup.find("p")
    main = soup.find("main")
    if main:
        p = main.find("p")
    if p:
        return p.get_text(strip=True)
    return ""