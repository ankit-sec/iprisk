#!/usr/bin/env python3

import requests
import sys
import argparse
from colorama import Fore, Style, init

init(autoreset=True)

def banner():
    print(Fore.CYAN + """
 ██╗██████╗ ██████╗ ██╗███████╗██╗  ██╗
 ██║██╔══██╗██╔══██╗██║██╔════╝██║ ██╔╝
 ██║██████╔╝██████╔╝██║███████╗█████╔╝ 
 ██║██╔═══╝ ██╔══██╗██║╚════██║██╔═██╗ 
 ██║██║     ██║  ██║██║███████║██║  ██╗
 ╚═╝╚═╝     ╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝
        IP Risk Checker | Kali Linux | by Ankit Kumar
    """)

def fetch_ip(ip):
    url = f"http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,isp,org,as,proxy,hosting,timezone,query"
    try:
        res = requests.get(url, timeout=10).json()
        return res
    except requests.exceptions.RequestException:
        print(Fore.RED + "Network error ❌")
        sys.exit(1)

def risk_engine(data):
    score = 0
    reasons = []

    org = data.get("org", "").lower()
    asn = data.get("as", "").lower()

    cloud_keywords = [
        "amazon", "aws", "google", "azure",
        "digitalocean", "linode", "ovh", "vps", "cloud"
    ]

    if data.get("proxy"):
        score += 30
        reasons.append("Proxy detected")

    if data.get("hosting"):
        score += 25
        reasons.append("Hosting / Datacenter IP")

    if "tor" in org:
        score += 50
        reasons.append("Tor network detected")

    if any(k in org or k in asn for k in cloud_keywords):
        score += 20
        reasons.append("Cloud / VPS ASN")

    if score <= 20:
        level = "LOW"
    elif score <= 50:
        level = "MEDIUM"
    else:
        level = "HIGH"

    return score, level, reasons

def display(data):
    print(Fore.GREEN + "\n[+] IP Information\n")
    print(f"IP Address : {data['query']}")
    print(f"Country    : {data['country']}")
    print(f"Region     : {data['regionName']}")
    print(f"City       : {data['city']}")
    print(f"ISP        : {data['isp']}")
    print(f"Org        : {data['org']}")
    print(f"ASN        : {data['as']}")
    print(f"Timezone  : {data['timezone']}")
    print(f"Proxy     : {data['proxy']}")
    print(f"Hosting   : {data['hosting']}")

def main():
    parser = argparse.ArgumentParser(
        description="IP Risk Checker - Kali Linux CLI Tool"
    )
    parser.add_argument("-i", "--ip", required=True, help="Target IP address")
    parser.add_argument("-q", "--quiet", action="store_true", help="Quiet mode")

    args = parser.parse_args()

    if not args.quiet:
        banner()

    res = fetch_ip(args.ip)

    if res.get("status") != "success":
        print(Fore.RED + "Invalid IP Address ❌")
        sys.exit(1)

    display(res)

    score, level, reasons = risk_engine(res)

    color = Fore.GREEN if level == "LOW" else Fore.YELLOW if level == "MEDIUM" else Fore.RED

    print(color + f"\n⚠️ Risk Score : {score}")
    print(color + f"🚨 Risk Level : {level}")

    print("\nReasons:")
    for r in reasons:
        print(f" - {r}")

if __name__ == "__main__":
    main()
