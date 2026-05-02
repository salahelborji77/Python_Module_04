def main() -> None:
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols\n")
    try:
        print("SECURE EXTRACTION:")
        with open("classified_data.txt", "r") as file:
            content = file.read()
            print(content)
        print("\nSECURE PRESERVATION:")
        with open("security_protocols.txt", "w") as file:
            file.write("[CLASSIFIED] New security protocols archived\n")
            print("[CLASSIFIED] New security protocols archived")
        print("Vault automatically sealed upon completion")
    except FileNotFoundError:
        print("File not Found.")
    except PermissionError:
        print("Access denide.")
    except Exception as err:
        print(f"{err}")
    print("\nAll vault operations completed with maximum security.")


if __name__ == "__main__":
    try:
        main()
    except Exception as err:
        print(f"{err}")
