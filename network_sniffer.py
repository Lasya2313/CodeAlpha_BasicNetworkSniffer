
from scapy.all import sniff, IP, TCP, UDP, ICMP
from scapy.all import get_if_list, get_if_addr
from datetime import datetime
from collections import Counter

MY_IP = "192.168.1.21"
PACKET_COUNT = 10

protocol_count = Counter()
total_packets = 0


def find_interface():
    for interface in get_if_list():
        try:
            if get_if_addr(interface) == MY_IP:
                return interface
        except Exception:
            continue
    return None


def analyze_packet(packet):
    global total_packets

    if IP not in packet:
        return

    source_ip = packet[IP].src
    destination_ip = packet[IP].dst
    packet_size = len(packet)

    source_port = "-"
    destination_port = "-"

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
        protocol = "Other IP"

    # Payload preview (first 20 bytes)
    payload = bytes(packet[IP].payload)
    payload_preview = payload[:20].hex()

    total_packets += 1
    protocol_count[protocol] += 1

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n=======================================")
    print("       CODEALPHA NETWORK SNIFFER")
    print("=======================================")
    print("Timestamp       :", timestamp)
    print("Source IP       :", source_ip)
    print("Destination IP  :", destination_ip)
    print("Protocol        :", protocol)
    print("Source Port     :", source_port)
    print("Destination Port:", destination_port)
    print("Packet Size     :", packet_size, "bytes")
    print("Payload Preview :", payload_preview)


if __name__ == "__main__":

    print("Starting CodeAlpha Network Sniffer...")

    interface = find_interface()

    if interface is None:
        print("Wi-Fi interface not found!")

    else:
        print("Active Interface:", interface)
        print("Capturing", PACKET_COUNT, "packets...")

        try:
            sniff(
                iface=interface,
                filter="ip",
                prn=analyze_packet,
                count=PACKET_COUNT,
                store=False
            )

            print("\n========== CAPTURE SUMMARY ==========")
            print("Total Packets:", total_packets)

            for protocol, count in protocol_count.items():
                print(protocol, ":", count)

            print("\nPacket capture completed!")

        except PermissionError:
            print("Please run PowerShell as Administrator.")

        except Exception as error:
            print("Error:", error)
