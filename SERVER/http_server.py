#!/usr/bin/env python3
import socket
import os

HOST = '0.0.0.0'
PORT = 8080
WEB_DIR = 'web'

os.makedirs(WEB_DIR, exist_ok=True)

def handle_request(client_socket, addr):
    try:
        request = client_socket.recv(1024).decode()
        print(f"[HTTP] Request from {addr}")

        lines = request.split('\n')
        if lines:
            parts = lines[0].split()
            if len(parts) >= 2:
                path = parts[1]
                if path == '/':
                    path = '/index.html'

                filepath = os.path.join(WEB_DIR, path.lstrip('/'))

                if os.path.exists(filepath) and os.path.isfile(filepath):
                    with open(filepath, 'rb') as f:
                        content = f.read()

                    if filepath.endswith('.html'):
                        content_type = 'text/html'
                    elif filepath.endswith('.css'):
                        content_type = 'text/css'
                    elif filepath.endswith('.jpg') or filepath.endswith('.jpeg'):
                        content_type = 'image/jpeg'
                    elif filepath.endswith('.png'):
                        content_type = 'image/png'
                    else:
                        content_type = 'text/plain'

                    response = f"HTTP/1.1 200 OK\r\nContent-Type: {content_type}\r\nContent-Length: {len(content)}\r\n\r\n".encode() + content
                else:
                    response = b"HTTP/1.1 404 Not Found\r\nContent-Type: text/html\r\n\r\n<h1>404 Not Found</h1>"

                client_socket.sendall(response)
                print(f"[HTTP] Served: {path}")
    except Exception as e:
        print(f"[HTTP] Error: {e}")
    finally:
        client_socket.close()

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"[HTTP] Listening on http://{HOST}:{PORT}")
        print(f"[HTTP] Web root: {os.path.abspath(WEB_DIR)}")

        while True:
            client_socket, addr = s.accept()
            handle_request(client_socket, addr)

if __name__ == "__main__":
    run_server()
