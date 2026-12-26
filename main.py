
import csv
from datetime import datetime
from scapy.all import sniff, IP, TCP, UDP, ICMP


def analyze_packet(packet):

    if IP in packet:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        source = packet[IP].src
        destination = packet[IP].dst

        source_port = ""
        destination_port = ""

        if TCP in packet:
            protocol = "TCP"
            source_port = packet[TCP].sport
            destination_port = packet[TCP].dport

        elif UDP in packet:
            protocol = "UDP"
            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport

        elif ICMP in packet:
            protocol = "ICMP"

        else:
            protocol = "Other"

        print("Source IP:", source)
        print("Destination IP:", destination)
        print("Protocol:", protocol)

        if source_port != "":
            print("Source Port:", source_port)
            print("Destination Port:", destination_port)

        print("-" * 40)

        with open("packets.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                timestamp,
                source,
                destination,
                protocol,
                source_port,
                destination_port
            ])


print("Starting Network Sniffer...")
print("Press CTRL + C to stop.\n")

with open("packets.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Timestamp",
        "Source IP",
        "Destination IP",
        "Protocol",
        "Source Port",
        "Destination Port"
    ])

sniff(
    filter="ip",
    prn=analyze_packet,
    store=False
)
