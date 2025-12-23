#!/usr/bin/env python3
import socket
import sys

def fetch_page(host, port, path='/'):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))

            request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
            s.sendall(request.encode())

            response = b""
            while True:
                chunk = s.recv(4096)
                if not chunk:
                    break
                response += chunk

            response_str = response.decode('utf-8', errors='ignore')
            parts = response_str.split('\r\n\r\n', 1)
            headers = parts[0]
            body = parts[1] if len(parts) > 1 else ""

            print("[HTTP] Headers:")
            print(headers)
            print("\n[HTTP] Body:")
            print(body)
            return True
    except Exception as e:
        print(f"[HTTP] Error: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python http_client.py <host> <port> [path]")
        sys.exit(1)

    host = sys.argv[1]
    port = int(sys.argv[2])
    path = sys.argv[3] if len(sys.argv) > 3 else '/'

    fetch_page(host, port, path)
