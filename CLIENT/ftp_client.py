#!/usr/bin/env python3
import socket
import os
import sys

def upload_file(host, port, filename):
    filepath = os.path.join("files_to_send", filename)

    if not os.path.exists(filepath):
        print(f"[FTP] File not found: {filepath}")
        return False

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
            print(s.recv(1024).decode().strip())

            s.sendall(f"STOR {filename}\n".encode())
            response = s.recv(1024).decode().strip()

            if response == "READY":
                with open(filepath, 'rb') as f:
                    while chunk := f.read(1024):
                        s.sendall(chunk)
                s.sendall(b"EOF")

                print(s.recv(1024).decode().strip())
                print(f"[FTP] ✅ Upload complete: {filename}")
                return True
            else:
                print(f"[FTP] Server error: {response}")
                return False
    except Exception as e:
        print(f"[FTP] Error: {e}")
        return False

def download_file(host, port, filename):
    os.makedirs("downloads", exist_ok=True)
    save_path = os.path.join("downloads", filename)

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
            print(s.recv(1024).decode().strip())

            s.sendall(f"RETR {filename}\n".encode())
            response = s.recv(1024).decode().strip()

            if response == "READY":
                with open(save_path, 'wb') as f:
                    while True:
                        chunk = s.recv(1024)
                        if chunk.endswith(b"EOF"):
                            f.write(chunk[:-3])
                            break
                        f.write(chunk)

                print(f"[FTP] ✅ Downloaded: {filename}")
                print(f"[FTP] Saved to: {os.path.abspath(save_path)}")
                return True
            else:
                print(f"[FTP] {response}")
                return False
    except Exception as e:
        print(f"[FTP] Error: {e}")
        return False

def list_files(host, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
            print(s.recv(1024).decode().strip())

            s.sendall(b"LIST\n")
            response = s.recv(1024).decode()
            print(f"[FTP] Files on server:\n{response}")
            return True
    except Exception as e:
        print(f"[FTP] Error: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python ftp_client.py <host> <port> <upload|download|list> [filename]")
        sys.exit(1)

    host = sys.argv[1]
    port = int(sys.argv[2])
    command = sys.argv[3].lower()

    if command == "upload" and len(sys.argv) == 5:
        upload_file(host, port, sys.argv[4])
    elif command == "download" and len(sys.argv) == 5:
        download_file(host, port, sys.argv[4])
    elif command == "list":
        list_files(host, port)
