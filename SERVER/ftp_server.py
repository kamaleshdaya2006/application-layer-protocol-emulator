#!/usr/bin/env python3
import socket
import threading
import os

HOST = '0.0.0.0'
PORT = 2121
STORAGE_DIR = 'storage'

os.makedirs(STORAGE_DIR, exist_ok=True)

def handle_client(conn, addr):
    print(f"[FTP] Client connected: {addr}")
    conn.sendall(b"220 FTP Server Ready\n")

    try:
        while True:
            data = conn.recv(1024).decode().strip()
            if not data:
                break

            print(f"[FTP] Command: {data}")

            if data.startswith("STOR"):
                filename = data.split()[1]
                filepath = os.path.join(STORAGE_DIR, filename)
                conn.sendall(b"READY\n")

                with open(filepath, 'wb') as f:
                    while True:
                        chunk = conn.recv(1024)
                        if chunk.endswith(b"EOF"):
                            f.write(chunk[:-3])
                            break
                        f.write(chunk)

                print(f"[FTP] Uploaded: {filename}")
                conn.sendall(b"226 Transfer complete\n")

            elif data.startswith("RETR"):
                filename = data.split()[1]
                filepath = os.path.join(STORAGE_DIR, filename)

                if os.path.exists(filepath):
                    conn.sendall(b"READY\n")
                    with open(filepath, 'rb') as f:
                        while chunk := f.read(1024):
                            conn.sendall(chunk)
                    conn.sendall(b"EOF")
                    print(f"[FTP] Downloaded: {filename}")
                else:
                    conn.sendall(b"550 File not found\n")

            elif data == "LIST":
                files = os.listdir(STORAGE_DIR)
                file_list = "\n".join(files) if files else "No files"
                conn.sendall(file_list.encode() + b"\n")

            elif data == "QUIT":
                conn.sendall(b"221 Goodbye\n")
                break

    except Exception as e:
        print(f"[FTP] Error: {e}")
    finally:
        conn.close()

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"[FTP] Listening on {HOST}:{PORT}")
        print(f"[FTP] Storage: {os.path.abspath(STORAGE_DIR)}")

        while True:
            conn, addr = s.accept()
            thread = threading.Thread(target=handle_client, args=(conn, addr))
            thread.start()

if __name__ == "__main__":
    run_server()
