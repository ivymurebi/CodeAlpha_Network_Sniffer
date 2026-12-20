# CodeAlpha_Network_Sniffer
A Python-based network packet sniffer developed using Scapy for a Cybersecurity Internship

## 1. Project Overview

The Basic Network Sniffer is a Python-based network monitoring tool developed using the Scapy library.

The project captures network packets and analyses their structure to provide insights into how data travels across a network. It displays useful packet information, including source and destination IP addresses, protocols, port numbers, packet sizes, timestamps and available payload data.


## 2. Project Objectives

The main objectives of this project are to:

- Understand how network packets travel between devices.
- Capture live network traffic using Python.
- Identify and analyse different network protocols.
- Examine packet headers and structures.
- Extract and display available packet payload information.
- Understand the role of timestamps in network monitoring.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming language |
| Scapy | Packet capturing and analysis |
| Kali Linux | Development and testing environment |
| Linux Terminal | Running and managing the program |

## 4. Features Implemented

The network sniffer includes the following features:

### Packet Capture
Captures live network traffic and processes packets as they are received.

### Packet Structure Analysis
Uses Scapy to display packet layers and their fields, including Ethernet, IP, TCP and UDP headers.

### IP Address Analysis
Displays source IP addresses, destination IP addresses and Time To Live (TTL) values.

### Protocol Identification
Identifies and displays supported protocols, including:
- TCP
- UDP
- ICMP
- DHCP

### Port Analysis
Displays source and destination port numbers for TCP and UDP packets.

### Payload Analysis
Detects available raw packet payloads and displays their size, a preview and hexadecimal representation.

### Timestamp Recording
Records the capture timestamp of each packet to help establish when network communication occurs.

### DHCP Analysis
Identifies DHCP traffic and extracts relevant information, including client MAC address, client IP, assigned IP, server IP and DHCP options.

### Packet Size Analysis
Calculates and displays the size of captured packets in bytes.

## 5. Tools and Libraries

The project uses the Scapy library to capture and inspect network packets.

Install Scapy using:

```bash
pip install scapy
```

## 6. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/ivymurebi/CodeAlpha_Network_Sniffer.git
```

### Step 2: Navigate into the project directory

```bash
cd CodeAlpha_Network_Sniffer
```

### Step 3: Install the required library

```bash
pip install scapy
```

### Step 4: Run the network sniffer

```bash
sudo python3 network_sniffer.py
```

Root privileges may be required to capture network traffic.

## 7. Testing and Results

The network sniffer was tested in a Kali Linux virtual machine.

During testing, the program successfully demonstrated:

- Capturing TCP and UDP network packets.
- Displaying source and destination IP addresses.
- Identifying network protocols and port numbers.
- Displaying packet structures using Scapy.
- Extracting available payload information.
- Recording packet timestamps.
- Identifying DHCP packets and displaying DHCP information.

Screenshots of the implementation and test results will be included in this repository.

## 8. Challenges Encountered

During development, several challenges were encountered:

- Resolving Python indentation and syntax errors.
- Correctly handling different packet layers.
- Understanding how Scapy represents packet structures.
- Handling DHCP information using the BOOTP layer.
- Managing payload extraction when raw data is unavailable.
- Implementing timestamp conversion and formatting.

These challenges provided practical experience in Python debugging and network packet analysis.

## 9. Learning Outcomes

Through this project, I gained practical experience in:

- Network packet capturing and monitoring.
- Understanding TCP, UDP, ICMP and DHCP.
- Analysing packet headers and network structures.
- Using Scapy for network analysis.
- Working with timestamps and packet payloads.
- Debugging Python applications in Kali Linux.

## 10. Limitations

- Encrypted HTTPS traffic generally cannot be interpreted as readable application data through ordinary packet inspection.
- The tool currently focuses on packet capture and analysis rather than advanced threat detection.
- Packet visibility depends on the network interface and permissions available to the user.

## 11. Ethical Considerations

This tool is intended for educational purposes and authorised network monitoring.

Network traffic should only be captured on networks where the user has permission to conduct monitoring. Sensitive information should not be collected, exposed or shared without authorisation.

## 12. Acknowledgement

This project was developed as part of the **CodeAlpha Cybersecurity Internship Programme**.

**Author:** Ivy Murebi

**Project:** Basic Network Sniffer

**Domain:** Cybersecurity

---

*Built with Python and Scapy.*
