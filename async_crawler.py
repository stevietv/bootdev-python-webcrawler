import asyncio
import aiohttp
from urllib.parse import urlparse
from crawl import extract_page_data, normalize_url, get_urls_from_html
class AsyncCrawler:
    def __init__(self, base_url, max_concurrency, max_pages):
        self.base_url = base_url
        self.base_domain = urlparse(base_url).netloc
        self.page_data = {}
        self.lock = asyncio.Lock()
        self.max_concurrency = max_concurrency
        self.max_pages = max_pages
        self.should_stop = False
        self.all_tasks = set()
        self.semaphore = asyncio.Semaphore(self.max_concurrency)
        self.session: aiohttp.ClientSession | None = None


    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        assert self.session is not None
        await self.session.close()

    async def add_page_visit(self, normalized_url):
        async with self.lock:
            if self.should_stop:
                return False

            if normalized_url in self.page_data:
                return False

            if len(self.page_data) >= self.max_pages:
                self.should_stop = True
                print("Reached maximum number of pages")
                for task in self.all_tasks:
                    if not task.done():
                        task.cancel()
                return False
            return True
        return None

    async def get_html(self, url: str) -> str:
        try:
            assert self.session is not None
            async with self.session.get(url, headers={"User-Agent": "BootCrawler/1.0"}) as r:
                if r.status >= 400:
                    raise Exception(f"HTTP Error -  status code: {r.status_code} {r.reason}")

                if not "text/html" in r.headers["content-type"]:
                    raise Exception(f"bad content type: {r.headers['content-type']}")

                return await r.text()
            return None
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None

    async def crawl_page(self, current_url):
        if self.should_stop:
            return

        if urlparse(current_url).netloc != self.base_domain:
            return

        normalized_url = normalize_url(current_url)

        is_new_page = await self.add_page_visit(normalized_url)

        if not is_new_page:
            return

        async with self.semaphore:
            print(f"Crawling {current_url} (Active: {self.max_concurrency - self.semaphore._value})")
            html = await self.get_html(current_url)
            if html is None:
                return

            page_object = extract_page_data(html, current_url)
            async with self.lock:
                self.page_data[normalized_url] = page_object

            next_urls = get_urls_from_html(html, current_url)

        if self.should_stop:
            return

        tasks: list[asyncio.Task] = []
        for link in next_urls:
            task = asyncio.create_task(self.crawl_page(link))
            tasks.append(task)
            self.all_tasks.add(task)

        if tasks:
            try:
                await asyncio.gather(*tasks, return_exceptions=True)
            finally:
                for task in tasks:
                    self.all_tasks.discard(task)

    async def crawl(self):
        await self.crawl_page(self.base_url)
        return self.page_data

async def crawl_site_async(base_url, max_concurrency= 3, max_pages= 10):
    async with AsyncCrawler(base_url, max_concurrency, max_pages) as crawler:
        await crawler.crawl()
        return crawler.page_data
    return None
