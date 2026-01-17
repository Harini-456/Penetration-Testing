def service_detection():
    services = {
        21: "FTP",
        22: "SSH",
        80: "HTTP",
        443: "HTTPS",
        3306: "MySQL"
    }

    print("\nService Detection:")
    for port, service in services.items():
        print(f"Port {port} -> {service}")
