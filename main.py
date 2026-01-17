from modules.banner import show_banner
from modules.port_scanner import port_scanner
from modules.service_detection import service_detection
from modules.password_checker import password_strength_checker

def main():
    show_banner()
    target_ip = input("\nEnter target IP: ")

    while True:
        print("\n1. Port Scanner")
        print("2. Service Detection")
        print("3. Password Strength Checker")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            port_scanner(target_ip)
        elif choice == "2":
            service_detection()
        elif choice == "3":
            password_strength_checker()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
