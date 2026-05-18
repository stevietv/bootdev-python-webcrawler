import sys
import requests

def main():
    args = sys.argv
    if len(args) < 2:
        print("no website provided")
        exit(1)

    if len(args) > 2:
        print("too many arguments provided")
        exit(1)

    base_url = args[1]
    print(f"starting crawl of: {base_url}")

    html = get_html(base_url)
    print(html)

def get_html(url: str) -> str:
    try:
        r = requests.get(url, headers={"User-Agent": "BootCrawler/1.0"})
    except Exception as e:
        raise Exception(f"network error while fetching {url}: {e}")

    if r.status_code >= 400:
        raise Exception(f"HTTP Error -  status code: {r.status_code} {r.reason}")

    if r.headers["content-type"] != "text/html":
        raise Exception(f"bad content type: {r.headers['content-type']}")

    return r.text

if __name__ == "__main__":
    main()
