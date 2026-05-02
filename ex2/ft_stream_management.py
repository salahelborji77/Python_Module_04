import sys


def main() -> None:
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    id_input = input("Input Stream active. Enter archivist ID:")
    repo = input("Input Stream active. Enter status report:")
    print()
    print(f"[STANDARD] Archive status from {id_input}: {repo}")
    print(
        "[ALERT] System diagnostic: Communication channels verified",
        file=sys.stderr
    )
    print("[STANDARD] Data transmission complete")
    print("\nThree-channel communication test successful.")


if __name__ == "__main__":
    try:
        main()
    except Exception as err:
        print(f"{err}")
    except KeyboardInterrupt as err:
        print(f"{err}")
