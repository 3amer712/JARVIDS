import socket
import time

# Run this on the OTHER device. TARGET = IP of the machine running JARVIDS (its Wi-Fi IP).
TARGET = "127.0.0.1"

# send one UDP packet
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(b'AAAAAAAAAAA', (TARGET, 443))  # 11 bytes same value OUT_BYTES
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(b'AAAAAAAAAAA', (TARGET, 443))  # 11 bytes same value OUT_BYTES
