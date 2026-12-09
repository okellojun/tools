import socket
import threading
import argparse
import termcolor
import subprocess
import platform
import ipaddress
from datetime import datetime

print(termcolor.colored("[*] Reborn Tech Ke - Advanced Port Scanner", 'cyan'))
print(termcolor.colored("[*] For Cybersecurity Use Only", 'yellow'))
print(termcolor.colored("[*] Starting up...\n", 'green'))

# Thread-safe global
open_ports = []
os_detection_output = None
scan_lock = threading.Lock()
print_lock = threading.Lock()

# === Host Alive Check via TCP Connect ===
def is_host_alive(ip, test_ports=[80, 443, 22, 53], timeout=0.5):
    for port in test_ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(timeout)
                sock.connect((ip, port))
                return True
        except:
            continue
    return False

# === Reverse DNS Lookup ===
def resolve_hostname(ip):
    try:
        hostname = socket.gethostbyaddr(ip)[0]
        print(termcolor.colored(f"[i] Hostname for {ip}: {hostname}", 'yellow'))
    except socket.herror:
        print(termcolor.colored(f"[!] No hostname found for {ip}", 'red'))

# === Banner Grabbing Port Scanner ===
def scan_port(ip, port, banner_grab=False, timeout=0.5):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            sock.connect((ip, port))
            banner = ''
            if banner_grab:
                try:
                    banner = sock.recv(1024).decode().strip()
                except:
                    banner = 'No Banner'
            with scan_lock:
                msg = f"[+] Port {port} is OPEN"
                if banner_grab:
                    msg += f" - Banner: {banner}"
                print(termcolor.colored(msg, 'green'))
                open_ports.append((port, banner))
    except:
        pass

# === Nmap OS and Service Detection ===
def run_nmap(ip, detect_os, detect_services, use_pn, verbose, timeout=60):
    global os_detection_output
    print(termcolor.colored(f"[~] Running Nmap on {ip}...", 'magenta'))

    args = ["nmap"]
    if detect_services:
        args.append("-sV")
    if detect_os:
        args.append("-O")
    if use_pn:
        args.append("-Pn")
    args.append(ip)

    try:
        result = subprocess.run(
            args,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        if result.returncode == 0:
            output = result.stdout
            os_detection_output = ""
            found_useful = False
            print(termcolor.colored("[✓] Nmap Result:\n", 'cyan'))
            for line in output.splitlines():
                if any(x in line for x in ["Running:", "OS details", "Aggressive OS guesses", "Service Info:", "PORT"]):
                    print(termcolor.colored(line, 'green'))
                    os_detection_output += line + "\n"
                    found_useful = True
            if not found_useful:
                os_detection_output = "[!] No detailed OS or service info found."
                print(termcolor.colored(os_detection_output, 'yellow'))
                if verbose:
                    print(termcolor.colored(output, 'blue'))
        else:
            os_detection_output = "[!] Nmap failed or returned no result"
            print(termcolor.colored(os_detection_output, 'red'))
    except subprocess.TimeoutExpired:
        os_detection_output = "[!] Nmap OS detection timed out"
        print(termcolor.colored(os_detection_output, 'red'))
    except FileNotFoundError:
        os_detection_output = "[!] Nmap is not installed or not in PATH"
        print(termcolor.colored(os_detection_output, 'red'))

# === Run Full Scan ===
def run_scan(ip, port_range, threads, banner_grab, test_ports, detect_os, detect_services, skip_icmp, verbose, nmap_timeout):
    if not skip_icmp and not is_host_alive(ip, test_ports=test_ports):
        print(termcolor.colored(f"[x] Host {ip} appears to be down (no response on test ports). Skipping...", 'red'))
        return

    print(termcolor.colored(f"\n[~] Scanning {ip} on ports 1 to {port_range}...", 'blue'))
    resolve_hostname(ip)
    start_time = datetime.now()

    if detect_os or detect_services:
        run_nmap(ip, detect_os, detect_services, use_pn=skip_icmp, verbose=verbose, timeout=nmap_timeout)

    thread_list = []
    for port in range(1, port_range + 1):
        t = threading.Thread(target=scan_port, args=(ip, port, banner_grab))
        thread_list.append(t)
        t.start()
        if len(thread_list) >= threads:
            for thread in thread_list:
                thread.join()
            thread_list = []

    for thread in thread_list:
        thread.join()

    duration = datetime.now() - start_time
    print(termcolor.colored(f"\n[✓] Scan Complete in {duration}", 'cyan'))

# === Export Results ===
def export_results(ip):
    filename = f"scan_results_{ip.replace('.', '_')}.txt"
    with open(filename, 'w') as f:
        f.write(f"Scan results for {ip}\n")
        f.write("Open Ports:\n")
        for port, banner in open_ports:
            f.write(f"Port {port} - {banner}\n")
        if os_detection_output:
            f.write("\nOS & Service Detection:\n")
            f.write(os_detection_output + "\n")
    print(termcolor.colored(f"[+] Results saved to {filename}", 'yellow'))

# === Validate IP ===
def validate_ip(ip):
    try:
        ipaddress.ip_address(ip)
        return True
    except:
        return False

# === Main Function ===
def main():
    parser = argparse.ArgumentParser(description="Reborn Tech Ke - Advanced Port Scanner")
    parser.add_argument('--target', type=str, required=True, help="Target IP address or comma-separated list")
    parser.add_argument('--ports', type=int, default=1024, help="Number of ports to scan (default: 1024)")
    parser.add_argument('--threads', type=int, default=100, help="Max number of threads (default: 100)")
    parser.add_argument('--banner', action='store_true', help="Enable banner grabbing")
    parser.add_argument('--export', action='store_true', help="Export results to a file")
    parser.add_argument('--os-detect', action='store_true', help="Use Nmap to detect OS")
    parser.add_argument('--detect-services', action='store_true', help="Use Nmap for service version detection")
    parser.add_argument('--no-ping', action='store_true', help="Skip host alive check (like Nmap -Pn)")
    parser.add_argument('--test-ports', type=str, default="80,443,53", help="Comma-separated ports for host availability")
    parser.add_argument('--verbose', action='store_true', help="Show full Nmap output if filtered info is missing")
    parser.add_argument('--nmap-timeout', type=int, default=60, help="Set timeout for Nmap subprocess (default: 60 seconds)")

    args = parser.parse_args()
    targets = args.target.split(',')
    test_ports = [int(p.strip()) for p in args.test_ports.split(',')]

    for ip in targets:
        ip = ip.strip()
        if not validate_ip(ip):
            print(termcolor.colored(f"[!] Invalid IP address: {ip}", 'red'))
            continue

        global open_ports
        open_ports = []
        global os_detection_output
        os_detection_output = ""

        run_scan(
            ip=ip,
            port_range=args.ports,
            threads=args.threads,
            banner_grab=args.banner,
            test_ports=test_ports,
            detect_os=args.os_detect,
            detect_services=args.detect_services,
            skip_icmp=args.no_ping,
            verbose=args.verbose,
            nmap_timeout=args.nmap_timeout
        )

        if args.export:
            export_results(ip)

if __name__ == "__main__":
    main()

