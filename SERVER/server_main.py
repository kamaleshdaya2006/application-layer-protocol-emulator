#!/usr/bin/env python3
import os

def main():
    print("=" * 60)
    print("       MULTI-PROTOCOL SERVER")
    print("=" * 60)
    print("1. FTP Server  (Port 2121)")
    print("2. HTTP Server (Port 8080)")
    print("3. SMTP Server (Port 2525)")
    print("4. SNMP Server (Port 16100)")
    print("=" * 60)

    choice = input("\nSelect server to run (1-4): ").strip()

    if choice == "1":
        print("\nStarting FTP Server...")
        os.system("python ftp_server.py")
    elif choice == "2":
        print("\nStarting HTTP Server...")
        os.system("python http_server.py")
    elif choice == "3":
        print("\nStarting SMTP Server...")
        os.system("python smtp_server.py")
    elif choice == "4":
        print("\nStarting SNMP Server...")
        os.system("python snmp_server.py")
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
