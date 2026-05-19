import sys
import requests
from crawl import crawl_page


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

    results = crawl_page(base_url)

    print(f"{len(results)} pages found")
    for result in results.values():
        print(f"- {result['url']}: {len(result['outgoing_links'])} outgoing links")

if __name__ == "__main__":
    main()
