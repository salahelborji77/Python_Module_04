def main() -> None:
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")

    filename = "ancient_fragment.txt"
    value = False
    try:
        print(f"Accessing Storage Vault: {filename}")
        file = open(filename, "r")
        print("Connection established...\n")
        value = True
        content = file.read()
        print("RECOVERED DATA:")
        print(content)
    except FileNotFoundError:
        print(f"ERROR: File {filename} Not Found.")
    except PermissionError:
        print("ERROR: Permission denied.")
    finally:
        if value:
            file.close()
    print("\nData recovery complete. Storage unit disconnected")


if __name__ == "__main__":
    try:
        main()
    except Exception as err:
        print(f"{err}")
