# 🔍 Advanced Port Scanner
**Developed by Reborn Tech Ke**  
Cybersecurity Tool for Ethical Use Only

---

## 📌 Overview

The **Advanced Port Scanner** is a lightweight, multithreaded network reconnaissance tool developed for cybersecurity professionals. It allows you to quickly scan one or more target IPs for open TCP ports, grab service banners, and optionally export results.

> ⚠️ This tool is intended strictly for educational and authorized use within a cybersecurity context. Unauthorized scanning of networks is illegal and unethical.

---

## 🚀 Features

- ✅ **Multithreaded scanning** for fast performance
- ✅ **TCP port scanning** (up to any range)
- ✅ **Banner grabbing** (optional)
- ✅ **Multiple targets** support
- ✅ **Results export** to `.txt` file
- ✅ **Command-line interface** with argument parsing
- ✅ **Colored terminal output** for better readability
- ✅ **Input validation** for IP addresses

---

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/portscanner.git
   cd portscanner
2. **Install Dependancies**
    ```bash
    pip install termcolor
3. **Run the scanner**
    python portscanner.py --target 192.168.1.1


## Usage

**Basic Syntax:**
python portscanner.py --target <IP(s)> [options]

**Example Commands**
Scan a single host (default first 1024 ports):
    ```bash
    python portscanner.py --target 192.168.1.10

Scan multiple targets:
    ```bash
    python portscanner.py --target 192.168.1.1,192.168.1.2
Scan with banner grabbing:
    ```bash
    python portscanner.py --target 10.0.0.5 --banner
Export scan results to file:
    ```bash
    python portscanner.py --target 192.168.0.100 --export


Full example with all options:  
    ```bash
    python portscanner.py --target 192.168.1.1 --ports 200 --threads 100 --banner --export
    
Using Configurable TCP Host Check before Check
    ```bash
    python portscanner.py --target 192.168.1.10 --test-ports 22,80 --banner --export

# Full feature scan with export
python port-scanner.py --target 192.168.1.10 --ports 100 --banner --os-detect --detect-services --export --no-ping

# Quick scan for multiple targets
python scanner.py --target 192.168.1.10,192.168.1.15 --ports 50

    
## Options

| Option      | Description                                 |
| ----------- | ------------------------------------------- |
| `--target`  | IP address(es) to scan (comma-separated)    |
| `--ports`   | Number of ports to scan (default: 1024)     |
| `--threads` | Number of concurrent threads (default: 100) |
| `--banner`  | Enable banner grabbing                      |
| `--export`  | Export results to `scan_results_<IP>.txt`   |

🔐 Legal Disclaimer

This software is intended for authorized penetration testing, network auditing, and cybersecurity training only.
Unauthorized use of this software to scan networks without permission may violate local laws and regulations.

🤝 Credits

Developed by Reborn Tech Ke
Cybersecurity Research
Made with 💻 in support of ethical hacking education.
