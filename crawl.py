from urllib.parse import urlsplit, urljoin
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

def get_urls_from_html(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    urls_present = soup.find_all("a")
    urls = []
    for url in urls_present:
        if url["href"]:
            try:
                absolute_url = urljoin(base_url, url["href"])
                urls.append(absolute_url)
            except Exception as e:
                print(f"{str(e)}: {url['href']}")
    return urls


def get_images_from_html(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    imgs_present = soup.find_all("img")
    images = []
    for img in imgs_present:
        if img["src"]:
            try:
                absolute_img = urljoin(base_url, img["src"])
                images.append(absolute_img)
            except Exception as e:
                print(f"{str(e)}: {img['src']}")
    return images

def extract_page_data(html, page_url):
    return {
        "url": page_url,
        "heading": get_heading_from_html(html),
        "first_paragraph": get_first_paragraph_from_html(html),
        "outgoing_links": get_urls_from_html(html, page_url),
        "image_urls": get_images_from_html(html, page_url),
    }

