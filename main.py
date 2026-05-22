import sys
import requests
import asyncio
from async_crawler import crawl_site_async
from json_report import write_json_report
async def main():
    args = sys.argv
    if len(args) < 4:
        print("usage python main.py <base_url> <max_concurrency> <max_pages>")
        exit(1)

    if len(args) > 4:
        print("too many arguments provided")
        exit(1)

    base_url = args[1]

    if not args[2].isdigit():
        print("max concurrency must be an digit")
        exit(1)

    max_concurrency = int(args[2])

    if not args[3].isdigit():
        print("max page must be an digit")
        exit(1)

    max_pages = int(args[3])

    print(f"starting crawl of: {base_url}")

    results = await crawl_site_async(base_url, max_concurrency, max_pages)

    write_json_report(results)

if __name__ == "__main__":
    asyncio.run(main())