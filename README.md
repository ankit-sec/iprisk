# 🔐 IPRiskScan — IP Information & Risk Checker (Kali Linux CLI Tool)

**IPRiskScan** is a powerful **Cyber Security & OSINT-based command-line tool** designed to analyze any IP address and calculate its **risk level** using multiple intelligence factors.

This tool is built especially for **Kali Linux users, ethical hackers, SOC analysts, penetration testers, and cyber security students**.

---

## 🚀 Features

* 🌍 IP Geolocation (Country, Region, City)
* 🏢 ISP, Organization & ASN Information
* 🕵️ Proxy / VPN / Hosting Detection
* ☁️ Cloud & Datacenter IP Identification
* 🧠 **Advanced Score-Based Risk Engine**
* ⚠️ Risk Levels: **LOW / MEDIUM / HIGH**
* 🐧 Kali Linux–style CLI Interface
* 🎨 Clean & Colorized Terminal Output

---

## 🧠 Advanced Risk Engine

IPRiskScan evaluates an IP address using multiple indicators, including:

* Proxy and hosting flags
* Tor network detection
* Cloud / VPS ASN analysis
* Organization keyword intelligence

Each factor contributes to a **risk score**, which is then used to determine the final **risk level** of the IP address.

---

## 🛠️ Installation

```bash
git clone https://github.com/yourusername/IPRiskScan.git
cd iprsik
pip3 install -r requirements.txt
chmod +x iprisk.py
```

---

## ▶️ Usage

Scan a single IP address:

```bash
./iprisk.py -i 8.8.8.8
```

Quiet mode:

```bash
./iprisk.py -i 1.1.1.1 -q
```

---

## 📸 Sample Output

```
IP Address : 8.8.8.8
Country    : United States
ISP        : Google LLC
Hosting    : True

Risk Score : 45
Risk Level : MEDIUM
```

---

## 🎯 Use Cases

* Cyber Security Learning & Practice
* OSINT Investigations
* SOC / Blue Team Analysis
* VPN & Proxy Detection
* IP Reputation Awareness
* Educational YouTube Content

---

## ⚠️ Disclaimer

This tool is intended **for educational and security awareness purposes only**.
The author is not responsible for any misuse of this tool.

---

## 👨‍💻 Author

**Ankit Kumar**
Cyber Security Enthusiast | Ethical Hacker | Kali Linux User

---

## ⭐ Support

If you find this project useful, please **give it a ⭐ star** on GitHub.
Contributions, issues, and feature requests are welcome!
