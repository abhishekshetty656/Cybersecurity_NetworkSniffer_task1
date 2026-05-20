# Basic Network Sniffer

## Description

This project is a Basic Network Sniffer developed using Python and the Scapy library. The program captures live network packets and analyzes important packet information such as source IP address, destination IP address, and network protocols.

The project helps in understanding how data flows through a network and introduces the basics of packet analysis in cybersecurity.

---

## Features

* Captures live network packets
* Displays Source IP address
* Displays Destination IP address
* Detects protocols such as TCP and UDP
* Simple and beginner-friendly implementation

---

## Technologies Used

* Python
* Scapy
* VS Code
* Npcap

---

## Installation

### Step 1: Install Python

Download Python from:
https://www.python.org/downloads/

### Step 2: Install Scapy

Open terminal and run:

```bash
pip install scapy
```

### Step 3: Install Npcap (For Windows)

Download from:
https://npcap.com/#download

During installation enable:

* Install Npcap in WinPcap API-compatible Mode

---

## How to Run the Project

Open terminal inside the project folder and run:

```bash
python Sniffer.py
```

Generate network traffic by:

* Opening websites
* Running ping commands

Example:

```bash
ping google.com
```

---

## Sample Output

```text
Packet Captured

Source IP      : 192.168.1.1
Destination IP : 192.168.1.4
Protocol       : UDP
```

---

## Project Objective

The objective of this project is to learn:

* Packet sniffing
* Network traffic analysis
* TCP/IP protocols
* Basics of cybersecurity and networking

---

## Learning Outcome

Through this project, I learned how network packets are captured and analyzed using Python and Scapy. It improved my understanding of IP addressing, protocols, and network communication.

---

## Author

Abhishek
