#!/usr/bin/env python3

import socket
import sys

def send_email(host, port, subject, body):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
            print("[SMTP] " + s.recv(1024).decode().strip())
            # Send mail data with CRLF and end with a single period line
            s.sendall(f"Subject: {subject}\r\n".encode())
            for line in body.split('\\n'):
                s.sendall(f"{line}\r\n".encode())
            s.sendall(b".\r\n")
            response = s.recv(1024).decode().strip()
            print("[SMTP] " + response)
            if "250 OK" in response:
                print("[SMTP] ✅ Email sent!")
                return True
            else:
                print("[SMTP] ❌ Failed")
                return False
    except Exception as e:
        print(f"[SMTP] Error: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Usage: python smtp_client.py <host> <port> <subject> <body>")
        sys.exit(1)
    host = sys.argv[1]
    port = int(sys.argv[2])
    subject = sys.argv[3]
    body = sys.argv[4]
    send_email(host, port, subject, body)