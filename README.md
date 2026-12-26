# Basic Network Sniffer

## Project Overview
This project is a basic network sniffer developed using Python and Scapy as part of my CodeAlpha Cybersecurity Internship.

It captures network packets and displays useful information about network traffic.

## Features
- Captures live IP packets.
- Displays source and destination IP addresses.
- Identifies TCP, UDP, and ICMP protocols.
- Displays source and destination ports.
- Records packet timestamps.
- Saves captured packet information into a CSV file.

## Technologies Used
- Python 3.13
- Scapy 2.8.0
- Npcap
- CSV

## Requirements
- Python 3.13
- Scapy
- Npcap installed on Windows

## Installation

Install the required library:

```bash
pip install -r requirements.txt
```

## How to Run

Run the following command:

```bash
python main.py
```

Press `CTRL + C` to stop packet capture.

## Output
The program displays packet information in the terminal and saves the captured records in `packets.csv`.

## Project Files
- `main.py` – Main network sniffer program.
- `requirements.txt` – Required Python library.
- `packets.csv` – Captured packet records.
- `CSV_Output.png` – Screenshot of CSV output.

## Disclaimer
This project is developed for educational purposes and authorized network monitoring only. Only capture traffic on networks you own or have permission to monitor.