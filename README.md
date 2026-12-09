

**# CodeAlpha Basic Network Sniffer**



**## Project Overview**

**This project is a Python-based network packet sniffer developed as part of the CodeAlpha Cybersecurity Internship.**



**It captures and analyzes IP packets from the active Wi-Fi network interface using the Scapy library.**



**The tool displays important packet information such as source IP address, destination IP address, protocol, port numbers, packet size, and a hexadecimal payload preview.**



**## Features**

**- Captures live network packets.**

**- Identifies source and destination IP addresses.**

**- Detects TCP, UDP, ICMP, and other IP protocols.**

**- Displays source and destination port numbers.**

**- Calculates packet size in bytes.**

**- Displays the first 20 bytes of packet payload in hexadecimal format.**

**- Generates a protocol-wise packet count summary.**



**## Technologies Used**

**- Python 3**

**- Scapy**

**- Npcap**

**- Windows 11**



**## Project Structure**



**```text**

**CodeAlpha\_BasicNetworkSniffer/**

**│**

**├── network\_sniffer.py**

**├── README.md**

**└── screenshots/**

**```**



**## Requirements**

**- Python 3 installed on Windows.**

**- Scapy library.**

**- Npcap installed.**

**- Administrator privileges may be required for packet capture.**



**## Installation**



**### 1. Install Scapy**



**```bash**

**python -m pip install scapy**

**```**



**### 2. Install Npcap**

**Install Npcap from its official website:**



**https://npcap.com/**



**### 3. Run the Project**



**Open PowerShell in the project directory and execute:**



**```bash**

**python network\_sniffer.py**

**```**



**The program captures 10 IP packets from the active Wi-Fi interface.**



**## Sample Output**



**```text**

**Starting CodeAlpha Network Sniffer...**

**Active Interface: Wi-Fi interface**

**Capturing 10 packets...**



**Source IP       : 192.168.1.21**

**Destination IP  : 142.250.205.197**

**Protocol        : TCP**

**Source Port     : 64421**

**Destination Port: 443**

**Packet Size     : 55 bytes**

**Payload Preview : Hexadecimal data**



**========== CAPTURE SUMMARY ==========**

**Total Packets: 10**

**TCP : 10**



**Packet capture completed!**

**```**



**\*Note: Actual packet information and protocol counts vary depending on network activity.\***



**## Learning Outcomes**

**- Understanding network packet structures.**

**- Learning IP addressing and transport-layer protocols.**

**- Understanding TCP and UDP communication.**

**- Practical experience with Python and Scapy.**

**- Learning basic network traffic monitoring and analysis.**



**## Limitations**

**- Captures only a limited number of packets per execution.**

**- Displays a hexadecimal payload preview rather than decoding application content.**

**- Encrypted traffic such as HTTPS cannot be read as plain text.**

**- Protocol identification is based on packet headers.**



**## Disclaimer**

**This project is intended for educational purposes and authorized network monitoring only. Capture traffic only on devices and networks where you have permission.**



**## Internship**

**Developed as part of the CodeAlpha Cybersecurity Internship.**



**Project: Basic Network Sniffer**



