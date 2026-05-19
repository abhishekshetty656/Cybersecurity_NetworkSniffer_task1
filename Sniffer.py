from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP

# Function to process packets
def process_packet(packet):

    print("\n==============================")
    print("Packet Captured")
    print("==============================")

    # Check if packet contains IP layer
    if packet.haslayer(IP):

        ip_layer = packet[IP]

        # Print Source and Destination IP
        print(f"Source IP      : {ip_layer.src}")
        print(f"Destination IP : {ip_layer.dst}")

        # Check protocol
        if packet.haslayer(TCP):
            print("Protocol       : TCP")

        elif packet.haslayer(UDP):
            print("Protocol       : UDP")

        else:
            print("Protocol       : Other")

# Start sniffing
print("Starting Packet Sniffer...")
print("Capturing 10 packets...\n")

sniff(prn=process_packet, count=10)

print("\nSniffing Completed!")

