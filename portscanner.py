
import socket
import termcolor

def scan(target, ports):
	print('\n' + ' Starting Scan For ' + str(target))
	for port in range(1,ports):
		scan_port(target,port)


def scan_port(ipaddress, port):
	try:
		sock = socket.socket()
		sock.connect((ipaddress, port))
		print((f"[+] Port {port} is open on {ipaddress}"))
		#print("[*] Port Opened " + str(port))
		sock.close()
	except:
		#print((f"[-] Port {port} is Closed "))
		pass
print("[*] Welcome To PortScanner")
print("[*] Developed by Reborn Tech Ke")
print("[*] Developers are not liable to Misuse of the Software")
print("[+] Curtesy of  Cyber Security Training")
print("[+] Happy Scanning .....")
print(" ")
targets = input("[*] Enter Targets to Scan(Split them by ,): ")
ports = int(input("[*] Enter How many Ports You Want to Scan: "))
if ',' in targets:
	print(termcolor.colored(("[*] Scanning Multiple Targets"), 'green'))
	for ip_addr in targets.split(','):
		scan(ip_addr.strip(' '),ports)
else:
	scan(targets,ports)
