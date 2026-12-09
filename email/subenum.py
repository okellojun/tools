import requests
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed

def is_subdomain_alive(subdomain):
    try:
        response = requests.get(f"http://{subdomain}", timeout=2)
        if response.status_code < 400:
            print(f"[+] Found: {subdomain}")
            return subdomain
    except requests.exceptions.RequestException:
        pass
    return None

def load_wordlist(file_path):
    try:
        with open(file_path, 'r', encoding='latin-1') as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print(f"[!] Wordlist file '{file_path}' not found.")
        return []

def main():
    parser = argparse.ArgumentParser(description="Subdomain Enumeration Tool by Reborn Tech Ke")
    parser.add_argument("--domain", required=True, help="Target domain (e.g. example.com)")
    parser.add_argument("--wordlist", required=True, help="Path to wordlist file")
    parser.add_argument("--threads", type=int, default=20, help="Number of threads to use (default: 20)")
    args = parser.parse_args()

    domain = args.domain
    wordlist = load_wordlist(args.wordlist)

    print(f"\n[*] Enumerating subdomains for {domain} using {len(wordlist)} words with {args.threads} threads...\n")

    subdomains = [f"{word}.{domain}" for word in wordlist]

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        futures = [executor.submit(is_subdomain_alive, sub) for sub in subdomains]
        for _ in as_completed(futures):
            pass  # Output happens inside is_subdomain_alive()

if __name__ == "__main__":
    main()

