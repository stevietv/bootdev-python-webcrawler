from urllib.parse import urlsplit
def normalize_url(input_url: str) -> str:
    url = urlsplit(input_url)
    normalized_url = url.hostname + url.path.rstrip("/")
    return normalized_url.lower()

