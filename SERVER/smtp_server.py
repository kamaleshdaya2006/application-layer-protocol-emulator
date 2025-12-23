#!/usr/bin/env python3

import socket
import os
from datetime import datetime

HOST = '0.0.0.0'
PORT = 2525
MAILBOX_DIR = 'mailbox'

os.makedirs(MAILBOX_DIR, exist_ok=True)

def handle_client(conn, addr):
    print(f"[SMTP] Client connected: {addr}")
    conn.sendall(b"220 SMTP Server Ready\r\n")
    mail_data = []
    try:
        while True:
            line_bytes = b""
            # read until newline
            while not line_bytes.endswith(b"\n"):
                chunk = conn.recv(1)
                if not chunk:
                    break
                line_bytes += chunk
            if not line_bytes:
                break
            line = line_bytes.decode().rstrip('\r\n')
            if line == ".":
                # save the email
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"mail_{addr[0].replace('.', '_')}_{timestamp}.txt"
                filepath = os.path.join(MAILBOX_DIR, filename)
                with open(filepath, 'w') as f:
                    f.write(f"From: {addr[0]}:{addr[1]}\n")
                    f.write(f"Time: {datetime.now()}\n")
                    f.write("-" * 50 + "\n")
                    f.write("\n".join(mail_data))
                conn.sendall(b"250 OK - Mail saved\r\n")
                print(f"[SMTP] Email saved: {filename}")
                break
            elif line.upper() == "QUIT":
                conn.sendall(b"221 Goodbye\r\n")
                break
            else:
                mail_data.append(line)
    except Exception as e:
        print(f"[SMTP] Error: {e}")
    finally:
        conn.close()

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"[SMTP] Listening on {HOST}:{PORT}")
        while True:
            conn, addr = s.accept()
            handle_client(conn, addr)

if __name__ == "__main__":
    run_server()
