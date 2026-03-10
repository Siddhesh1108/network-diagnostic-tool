print("""
====================================
   NETWORK DIAGNOSTIC CLI TOOL
====================================
""")


import socket
import subprocess
import platform

def get_ip(domain):
    try:
        ip = socket.gethostbyname(domain)
        print("IP Address:", ip)
    except:
        print("Unable to resolve domain")

def ping_host(host):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "4", host]
    subprocess.call(command)

def dns_lookup(domain):
    try:
        result = socket.getaddrinfo(domain, None)
        print("DNS Records:")
        for item in result:
            print(item[4][0])
    except:
        print("DNS lookup failed")

def traceroute(host):
    command = "tracert" if platform.system().lower() == "windows" else "traceroute"
    subprocess.call([command, host])

def menu():
    while True:
        print("\n--- Network Diagnostic Tool ---")
        print("1. Get IP Address")
        print("2. Ping Host")
        print("3. DNS Lookup")
        print("4. Traceroute")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            domain = input("Enter domain: ")
            get_ip(domain)

        elif choice == "2":
            host = input("Enter host: ")
            ping_host(host)

        elif choice == "3":
            domain = input("Enter domain: ")
            dns_lookup(domain)

        elif choice == "4":
            host = input("Enter host: ")
            traceroute(host)

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice")

menu()