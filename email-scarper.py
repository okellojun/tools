import requests
import urllib.parse
from bs4 import BeautifulSoup
from collections import deque
import re
import time
import random
from termcolor import colored

print(colored("[+] Developed by Reborn Tech Ke...", "cyan"))
print(colored("[+] Courtesy of Cyber Security Training", "yellow"))
print(colored("[+] Starting Email Scraper...\n", "green"))

# === USER INPUT ===
user_url = input(colored("[+] Enter Target URL To Scan: ", "white")).strip()
max_pages = 100
urls = deque([user_url])

# === INIT ===
scraped_urls = set()
emails = set()

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/122.0 Safari/537.36"
}

email_regex = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

count = 0

try:
    while urls and count < max_pages:
        count += 1
        url = urls.popleft()
        scraped_urls.add(url)

        parts = urllib.parse.urlsplit(url)
        base_url = f"{parts.scheme}://{parts.netloc}"
        path = url[:url.rfind('/')+1] if '/' in parts.path else url

        print(colored(f"[{count}] Processing: {url}", "cyan"))

        try:
            response = requests.get(url, headers=headers, timeout=6)
        except (requests.exceptions.RequestException, requests.exceptions.InvalidURL):
            print(colored(f"[!] Skipping invalid or unreachable: {url}", "red"))
            continue

        # === Extract emails
        new_emails = set(re.findall(email_regex, response.text))
        if new_emails:
            print(colored(f"[+] Found {len(new_emails)} email(s)", "green"))
        emails.update(new_emails)

        # === Parse links
        soup = BeautifulSoup(response.text, "lxml")
        for anchor in soup.find_all("a"):
            href = anchor.get("href")
            if not href:
                continue

            # Build absolute link
            if href.startswith('/'):
                link = base_url + href
            elif href.startswith('http'):
                link = href
            else:
                link = urllib.parse.urljoin(path, href)

            # Stay in the same domain
            if urllib.parse.urlparse(link).netloc != urllib.parse.urlparse(user_url).netloc:
                continue

            if link not in scraped_urls and link not in urls:
                urls.append(link)

        # Optional delay to avoid rate-limiting
        time.sleep(random.uniform(0.5, 1.5))

except KeyboardInterrupt:
    print(colored("\n[-] Interrupted by user. Stopping scan...", "red"))

# === RESULTS
print(colored(f"\n[✓] Scraping complete. {len(emails)} unique email(s) found.\n", "cyan"))

for mail in sorted(emails):
    print(colored(mail, "yellow"))

# === Save to file
if emails:
    filename = f"emails_{urllib.parse.urlparse(user_url).netloc}.txt"
    with open(filename, 'w') as f:
        for mail in sorted(emails):
            f.write(mail + '\n')
    print(colored(f"\n[+] Emails saved to: {filename}", "green"))

