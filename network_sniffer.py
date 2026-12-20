from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw, DHCP, BOOTP
from datetime import datetime, timezone
def show_packet(packet):
    print("n--- PACKET CAPTURED ---")
    capture_time = datetime.fromtimestamp(
        float(packet.time), tz=timezone.utc
    ).astimezone()

    print("Timestamp:", capture_time.strftime("%Y-%m-%d %H:%M:%S.%f %Z"))
    print("\n--- PACKET STRUCTURE ---")
    print(packet.show(dump=True))


    if DHCP in packet:
        print("\n--- DHCP INFORMATION ---")
        if BOOTP in packet:
            print("Client MAC:", packet[BOOTP].chaddr[:6].hex(":"))
            print("Client IP:", packet[BOOTP].ciaddr)
            print("Assisgned IP:", packet[BOOTP].yiaddr)
            print("Server IP:", packet[BOOTP].siaddr)

        print("DHCP Options:")
        for option in packet[DHCP].options:
            if isinstance(option, tuple):
                print(f"{option[0]}: {option[1]}")

    if IP in packet:
        ip_layer= packet[IP]

        print("\n--- IP INFORMATION ---") 
        print("Source IP:", ip_layer.src)
        print("Destination IP:", ip_layer.dst)
        print("TTL:", ip_layer.ttl)

        print("\n--- PROTOCOL INFORMATION ---")
 
        if TCP in packet:
            print("Protocal: TCP")
            print("Source Port:", packet[TCP].sport)
            print("Destination Port:", packet[TCP].dport)

        elif UDP in packet:
            print("Protocal: UDP")
            print("Source Port:", packet[UDP].sport)
            print("Destination Port:", packet[UDP].dport) 

        elif ICMP in packet:
            print("Protocal: ICMP")
            print("ICMP Type:", packet[ICMP].type)
            print("ICMP Code:", packet[ICMP].code)

        else:
            print("Protocal: Other")

        print("Packet Size:", len(packet), "bytes")
    else:
        print("This packet does not contain an IPv4 layer")

        print("\n--- PACKET SIZE ---")
        print("Packet Size:", len(packet), "bytes")

        print("\n--- PAYLOAD ANALYSIS ---")

        if Raw in packet:
            payload = bytes(packet[Raw].load)

            print("Payload detected!")
            print("Payload Size:", len(payload), "bytes")
            print("Payload Preview:", repr(payload), "bytes")
            print("Payload Hex:", payload[:64].hex())

        else:
            print("No Raw payload available in this packet.")
        print("\n======================================")


print("Starting Network Sniffer...")
print("Listening on eth0. Waiting for packets...")
sniff(
    iface="eth0",
    prn=show_packet,
    count=10,
    store=False
)
print("\nPacket capture completed!")
