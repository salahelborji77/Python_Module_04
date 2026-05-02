def main() -> None:
    filename = "new_discovery.txt"
    value = False
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    try:
        print(f"Initializing new storage unit: {filename}")
        file = open(filename, "w")
        print("Storage unit created successfully...\n")
        value = True
        contents = [
            "[ENTRY 001] New quantum algorithm discovered\n",
            "[ENTRY 002] Efficiency increased by 347%\n",
            "[ENTRY 003] Archived by Data Archivist trainee\n"
        ]
        print("Inscribing preservation data...")
        for content in contents:
            file.write(content)
            print(content, end="\0")
        print("\nData inscription complete. Storage unit sealed.")
        print(f"Archive '{filename}' ready for long-term preservation.")
    except PermissionError:
        print("erreur")
    finally:
        if value:
            file.close()


if __name__ == "__main__":
    try:
        main()
    except Exception as err:
        print(f"{err}")
