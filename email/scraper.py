
from bs4 import BeautifulSoup
import requests
import urllib.parse
from collections import deque
from utils import extract_emails

def crawl_and_scrape_emails(start_url, max_pages=100):
    urls = deque([start_url])
    scraped_urls = set()
    found_emails = set()

    count = 0

    while urls and count < max_pages:
        url = urls.popleft()
        if url in scraped_urls:
            continue

        scraped_urls.add(url)
        count += 1
        print(f"[{count}] Crawling: {url}")

        try:
            response = requests.get(url, timeout=5)
        except requests.RequestException:
            continue

        found_emails.update(extract_emails(response.text))

        soup = BeautifulSoup(response.text, "lxml")
        base_url = urllib.parse.urljoin(url, "/")

        for a_tag in soup.find_all("a", href=True):
            link = urllib.parse.urljoin(base_url, a_tag['href'])
            if link not in urls and link not in scraped_urls:
                urls.append(link)

    return found_emails

