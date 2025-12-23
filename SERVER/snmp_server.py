#!/usr/bin/env python3
import socket
import platform
import psutil
import json

HOST = '0.0.0.0'
PORT = 16100

def get_system_stats():
    return {
        'os': platform.system(),
        'os_version': platform.version(),
        'hostname': platform.node(),
        'cpu_percent': psutil.cpu_percent(interval=1),
        'memory_percent': psutil.virtual_memory().percent,
        'disk_percent': psutil.disk_usage('/').percent,
        'cpu_count': psutil.cpu_count()
    }

def run_server():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((HOST, PORT))
    print(f"[SNMP] UDP Listening on {HOST}:{PORT}")

    while True:
        data, addr = sock.recvfrom(1024)
        request = data.decode().strip().lower()
        print(f"[SNMP] Query: {request} from {addr}")

        stats = get_system_stats()

        if request == 'all':
            response = json.dumps(stats, indent=2)
        else:
            response = str(stats.get(request, f"Unknown: {request}"))

        sock.sendto(response.encode(), addr)

if __name__ == "__main__":
    run_server()
