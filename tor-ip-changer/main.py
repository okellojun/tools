#@author ************ Reborn Tech Ke ************
import time
import threading
import subprocess
import requests
from getpass import getpass
from stem import Signal
from stem.control import Controller

stop_event = threading.Event()

def get_current_ip():
    try:
        proxies = {
            'http': 'socks5h://127.0.0.1:9050',
            'https': 'socks5h://127.0.0.1:9050'
        }
        ip = requests.get('http://httpbin.org/ip', proxies=proxies, timeout=10).json()['origin']
        return ip
    except Exception as e:
        return f"[!] Could not fetch IP: {e}"

def change_ip(password):
    try:
        with Controller.from_port(port=9051) as controller:
            controller.authenticate(password=password)
            controller.signal(Signal.NEWNYM)
        time.sleep(5)  # Allow Tor to apply new circuit
        ip = get_current_ip()
        print(f"[+] [Auto] New Tor IP: {ip}")
    except Exception as e:
        print(f"[!] Failed to change IP: {e}")

def auto_ip_changer(password, delay):
    while not stop_event.is_set():
        change_ip(password)
        stop_event.wait(delay)

def run_proxychains_command(cmd):
    try:
        full_cmd = ['proxychains'] + cmd.split()
        subprocess.run(full_cmd)
    except Exception as e:
        print(f"[!] Failed to run command: {e}")

def main():
    try:
        tor_password = getpass("Enter Tor control password (hidden): ").strip()
        delay = int(input("How often should IP change (seconds): "))

        # Start background thread for automatic IP rotation
        ip_thread = threading.Thread(target=auto_ip_changer, args=(tor_password, delay), daemon=True)
        ip_thread.start()

        while True:
            print("\n[+] Options:")
            print("1. Run a command through Tor")
            print("2. Change IP manually now")
            print("3. Show current IP")
            print("4. Exit")

            choice = input("Select an option (1-4): ").strip()

            if choice == '1':
                cmd = input("Enter command to run with proxychains: ")
                run_proxychains_command(cmd)
            elif choice == '2':
                change_ip(tor_password)
            elif choice == '3':
                print(f"[+] Current IP: {get_current_ip()}")
            elif choice == '4':
                print("Exiting...")
                stop_event.set()
                break
            else:
                print("Invalid option!")

    except KeyboardInterrupt:
        print("\n[!] Keyboard interrupt received. Aborting...")
        print("\n[*] Aborted ")
        stop_event.set()

if __name__ == "__main__":
    main()

