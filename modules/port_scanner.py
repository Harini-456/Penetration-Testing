import socket

COMMON_PORTS = [
    21, 22, 23, 25, 53,
    80, 110, 139, 143,
    443, 445, 3306, 8080
]

def port_scanner(target_ip):
    print(f"\nScanning common ports on {target_ip}...\n")
    open_ports = []

    for port in COMMON_PORTS:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.1)

        if sock.connect_ex((target_ip, port)) == 0:
            open_ports.append(port)

        sock.close()

    if open_ports:
        print("Open Ports Found:")
        for p in open_ports:
            print(f" - Port {p}")
    else:
        print("No common ports open.")
