import re
import csv
import json

def extract_emails(text):
    """Extract all emails from the given text using regex."""
    email_regex = r"[a-z0-9\.\-+_]+@[a-z0-9\.\-+_]+\.[a-z]+"
    return set(re.findall(email_regex, text, re.I))

def save_emails_to_file(emails, filename="scraped_emails.txt"):
    try:
        with open(filename, 'w') as f:
            for email in sorted(emails):
                f.write(email + '\n')
        print(f"[+] Saved {len(emails)} emails to {filename}")
    except Exception as e:
        print(f"[!] Failed to save emails: {e}")
        
def save_emails_to_csv(emails, filename="emails.csv"):
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Email"])
        for email in sorted(emails):
            writer.writerow([email])
    print(f"[+] Emails saved to {filename}")

def save_emails_to_json(emails, filename="emails.json"):
    with open(filename, 'w') as jsonfile:
        json.dump(sorted(list(emails)), jsonfile, indent=2)
    print(f"[+] Emails saved to {filename}")



