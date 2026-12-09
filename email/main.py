import argparse
import asyncio
from scraper_async import async_crawl_and_scrape_emails
from utils import (
    save_emails_to_file,
    save_emails_to_csv,
    save_emails_to_json
)

def main():
    parser = argparse.ArgumentParser(description="Email Scraper Toolkit by Reborn Tech Ke")
    parser.add_argument('--url', type=str, help="Target URL to scan")
    parser.add_argument('--max-pages', type=int, default=100, help="Max pages to crawl (default: 100)")
    parser.add_argument('--output', type=str, help="Filename to save emails")
    parser.add_argument('--format', choices=['txt', 'csv', 'json'], default='txt', help="Output file format")
    parser.add_argument('--no-prompt', action='store_true', help="Run without interactive prompts")

    args = parser.parse_args()

    print("\n[+] Developed by Reborn Tech Ke")
    print("[+] Courtesy of Cyber Security Training")
    print("[*] Email Scraper Toolkit (Async Edition)\n")

    # Prompt if URL not provided
    if not args.url and not args.no_prompt:
        args.url = input("[*] Enter target URL to scan: ").strip()

    if not args.url:
        print("[-] URL is required.")
        return

    print(f"\n[~] Starting scan for: {args.url}")
    emails = asyncio.run(async_crawl_and_scrape_emails(args.url, args.max_pages))

    print(f"\n[✓] Found {len(emails)} email(s):")
    for email in sorted(emails):
        print(f" - {email}")

    # Save based on CLI flags
    if args.output:
        if args.format == 'csv':
            save_emails_to_csv(emails, args.output)
        elif args.format == 'json':
            save_emails_to_json(emails, args.output)
        else:
            save_emails_to_file(emails, args.output)
    elif not args.no_prompt:
        save = input("\n[?] Save emails to file? (y/n): ").lower()
        if save == 'y':
            format_choice = input("[*] Choose format: (1) TXT (2) CSV (3) JSON): ").strip()
            if format_choice == '2':
                filename = input("[+] Enter filename (default: emails.csv): ").strip() or "emails.csv"
                save_emails_to_csv(emails, filename)
            elif format_choice == '3':
                filename = input("[+] Enter filename (default: emails.json): ").strip() or "emails.json"
                save_emails_to_json(emails, filename)
            else:
                filename = input("[+] Enter filename (default: scraped_emails.txt): ").strip() or "scraped_emails.txt"
                save_emails_to_file(emails, filename)
        else:
            print("[-] Emails not saved.")

if __name__ == "__main__":
    main()

