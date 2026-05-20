import sys
import requests
import asyncio
from async_crawler import crawl_site_async
async def main():
    args = sys.argv
    if len(args) < 2:
        print("no website provided")
        exit(1)

    if len(args) > 2:
        print("too many arguments provided")
        exit(1)

    base_url = args[1]
    print(f"starting crawl of: {base_url}")

    results = await crawl_site_async(base_url)

    print(f"{len(results)} pages found")
    for result in results.values():
        print(f"- {result['url']}: {len(result['outgoing_links'])} outgoing links")

if __name__ == "__main__":
    asyncio.run(main())