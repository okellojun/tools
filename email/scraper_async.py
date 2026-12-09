
import aiohttp
import asyncio
import re
import urllib.parse
from bs4 import BeautifulSoup
from collections import deque

EMAIL_REGEX = re.compile(r"[a-z0-9\.\-+_]+@[a-z0-9\.\-+_]+\.[a-z]+", re.I)

# Limit number of concurrent requests
SEM_LIMIT = 10

async def fetch(session, url, sem):
    async with sem:
        try:
            async with session.get(url, timeout=10) as response:
                if response.status == 200 and 'text/html' in response.headers.get('Content-Type', ''):
                    return await response.text()
        except Exception:
            pass
    return ''

async def process_url(url, session, base_url, path, scraped_urls, urls, emails, sem):
    html = await fetch(session, url, sem)
    if not html:
        return

    new_emails = set(EMAIL_REGEX.findall(html))
    emails.update(new_emails)

    soup = BeautifulSoup(html, 'lxml')
    for anchor in soup.find_all("a"):
        link = anchor.get("href", "")
        if link.startswith('/'):
            link = base_url + link
        elif not link.startswith('http'):
            link = path + link
        link = link.split('#')[0]
        if link and link not in urls and link not in scraped_urls:
            urls.append(link)

async def async_crawl_and_scrape_emails(start_url, max_pages=100):
    urls = deque([start_url])
    scraped_urls = set()
    emails = set()

    parts = urllib.parse.urlsplit(start_url)
    base_url = f'{parts.scheme}://{parts.netloc}'
    path = start_url[:start_url.rfind('/')+1] if '/' in parts.path else start_url

    sem = asyncio.Semaphore(SEM_LIMIT)

    async with aiohttp.ClientSession() as session:
        while urls and len(scraped_urls) < max_pages:
            batch = []
            while urls and len(batch) < SEM_LIMIT and len(scraped_urls) < max_pages:
                url = urls.popleft()
                if url in scraped_urls:
                    continue
                scraped_urls.add(url)
                print(f"[{len(scraped_urls)}] Crawling: {url}")
                task = asyncio.create_task(process_url(url, session, base_url, path, scraped_urls, urls, emails, sem))
                batch.append(task)

            if batch:
                await asyncio.gather(*batch)

    return emails

