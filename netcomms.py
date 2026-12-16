import subprocess
import re

def get_ip():
    try:
        output = subprocess.check_output("ipconfig", timeout=2).decode(errors="ignore")
        pattern = r"Wireless LAN adapter Wi-Fi:[\s\S]*?IPv4 Address[.\s]+:\s*([0-9]{1,3}(?:\.[0-9]{1,3}){3})"
        match = re.search(pattern, output)
        return match.group(1) if match else None
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None

def get_windows_router_ip():
    try:
        output = subprocess.check_output("ipconfig", timeout=2).decode(errors="ignore")
        pattern =  r"Default Gateway[^\r\n]*:\s*(?:[^\r\n]*[\r\n]+\s*)?(\d{1,3}(?:\.\d{1,3}){3})"
        match = re.search(pattern, output)
        return match.group(1) if match else None
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None

def get_mac():
    try:
        output = subprocess.check_output("getmac /v", timeout=2).decode(errors="ignore")
        pattern = r"^Wi-Fi\b.*?\b([0-9A-Fa-f]{2}(?:-[0-9A-Fa-f]{2}){5})\b"
        match = re.search(pattern, output, re.MULTILINE)
        return match.group(1) if match else None
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None

def get_DNS():
    try:
        output = subprocess.check_output('netsh interface ipv4 show dnsservers name="Wi-Fi"', timeout=2).decode(errors="ignore")
        pattern = r"(?:Statically Configured DNS Servers|DNS servers configured through DHCP):\s*([0-9]{1,3}(?:\.[0-9]{1,3}){3})(?:\s+([0-9]{1,3}(?:\.[0-9]{1,3}){3}))?"
        match = re.search(pattern, output)
        if match:
           return (
                match.group(1) if match.group(1) else None,
                match.group(2) if match.group(2) else None,
            )
        return None, None
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None, None

def get_adapter():
    try:
        output = subprocess.check_output("getmac /v", timeout=2).decode(errors="ignore")
        pattern = r"^Wi-Fi\s+(.*?)\s+[0-9A-Fa-f]{2}(?:-[0-9A-Fa-f]{2}){5}"
        match = re.search(pattern, output, re.MULTILINE)
        return match.group(1) if match else None
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None

def run_commands():
    ip = get_ip()
    print(f"WLAN IP Address: {ip}")

    router_ip = get_windows_router_ip()
    print(f"Router IP Address: {router_ip}")

    mac = get_mac()
    print(f"WLAN MAC Address: {mac}")

    dns = get_DNS()
    print(f"DNS Servers: {dns}")

    adapter = get_adapter()
    print(f"Network Adapter: {adapter}")

if __name__ == "__main__":
    run_commands()