#!/usr/bin/env python3
import os

def get_server_config():
    print("=" * 60)
    server_ip = input("Enter SERVER IP address: ").strip()
    print("=" * 60)
    return {
        'ftp': (server_ip, 2121),
        'http': (server_ip, 8080),
        'smtp': (server_ip, 2525),
        'snmp': (server_ip, 16100)
    }

def ftp_menu(host, port):
    while True:
        print("\n--- FTP CLIENT ---")
        print("1. Upload File")
        print("2. Download File")
        print("3. List Files")
        print("4. Back")

        choice = input("Choice: ").strip()

        if choice == "1":
            filename = input("Filename (from files_to_send/): ")
            os.system(f"python ftp_client.py {host} {port} upload {filename}")
        elif choice == "2":
            filename = input("Filename to download: ")
            os.system(f"python ftp_client.py {host} {port} download {filename}")
        elif choice == "3":
            os.system(f"python ftp_client.py {host} {port} list")
        elif choice == "4":
            break

def http_menu(host, port):
    print("\n--- HTTP CLIENT ---")
    path = input("Path (default '/'): ").strip() or '/'
    os.system(f"python http_client.py {host} {port} {path}")
    input("\nPress Enter...")

def smtp_menu(host, port):
    print("\n--- SMTP CLIENT ---")
    subject = input("Subject: ")
    body = input("Body: ")
    os.system(f'python smtp_client.py {host} {port} "{subject}" "{body}"')
    input("\nPress Enter...")

def snmp_menu(host, port):
    print("\n--- SNMP CLIENT ---")
    print("OIDs: os, hostname, cpu_percent, memory_percent, disk_percent, all")
    oid = input("OID: ").strip()
    os.system(f"python snmp_client.py {host} {port} {oid}")
    input("\nPress Enter...")

def main():
    config = get_server_config()

    while True:
        print("\n" + "=" * 60)
        print("       MULTI-PROTOCOL CLIENT")
        print("=" * 60)
        print("1. FTP  - File Transfer")
        print("2. HTTP - Web Browsing")
        print("3. SMTP - Send Email")
        print("4. SNMP - System Monitoring")
        print("5. Change Server IP")
        print("6. Exit")
        print("=" * 60)

        choice = input("\nSelect (1-6): ").strip()

        if choice == "1":
            ftp_menu(*config['ftp'])
        elif choice == "2":
            http_menu(*config['http'])
        elif choice == "3":
            smtp_menu(*config['smtp'])
        elif choice == "4":
            snmp_menu(*config['snmp'])
        elif choice == "5":
            config = get_server_config()
        elif choice == "6":
            print("Goodbye!")
            break

if __name__ == "__main__":
    os.makedirs("files_to_send", exist_ok=True)
    os.makedirs("downloads", exist_ok=True)
    main()
