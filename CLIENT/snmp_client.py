#!/usr/bin/env python3
import socket
import sys

def query_snmp(host, port, oid):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(5)

        sock.sendto(oid.encode(), (host, port))
        print(f"[SNMP] Querying {oid}...")

        data, addr = sock.recvfrom(4096)
        response = data.decode()

        print(f"[SNMP] Response:")
        print(response)

        sock.close()
        return True
    except socket.timeout:
        print("[SNMP] Timeout")
        return False
    except Exception as e:
        print(f"[SNMP] Error: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python snmp_client.py <host> <port> <oid>")
        sys.exit(1)

    host = sys.argv[1]
    port = int(sys.argv[2])
    oid = sys.argv[3]

    query_snmp(host, port, oid)
