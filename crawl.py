from urllib.parse import urlparse, urljoin
import requests
from bs4 import BeautifulSoup
def normalize_url(input_url: str) -> str:
    url = urlparse(input_url)
    normalized_url = url.netloc + url.path.rstrip("/")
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

def get_html(url: str) -> str:
    try:
        r = requests.get(url, headers={"User-Agent": "BootCrawler/1.0"})
    except Exception as e:
        raise Exception(f"network error while fetching {url}: {e}")

    if r.status_code >= 400:
        raise Exception(f"HTTP Error -  status code: {r.status_code} {r.reason}")

    if not "text/html" in r.headers["content-type"]:
        raise Exception(f"bad content type: {r.headers['content-type']}")

    return r.text

def crawl_page(base_url, current_url=None, page_data=None):
    if current_url is None:
        current_url = base_url
    if page_data is None:
        page_data = {}
    if urlparse(base_url).netloc != urlparse(current_url).netloc:
        return page_data

    normalized_url = normalize_url(current_url)

    if normalized_url in page_data:
        return page_data

    html = get_html(current_url)

    if html is None:
        return page_data

    page_object = extract_page_data(html, current_url)
    page_data[normalized_url] = page_object
    for link in page_object["outgoing_links"]:
        crawl_page(base_url, link, page_data)

    return page_data
