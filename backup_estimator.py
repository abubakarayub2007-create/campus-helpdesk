def read_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if value <= 0:
                print("Error: enter a whole number greater than 0.")
                continue
            return value
        except ValueError:
            print("Error: enter a valid whole number.")


def read_positive_float(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value <= 0:
                print("Error: enter a number greater than 0.")
                continue
            return value
        except ValueError:
            print("Error: enter a valid number.")


def main():
    print("=== Backup Estimator ===")
    num_files = read_positive_int("Number of files: ")
    copies = read_positive_int("Number of backup copies: ")
    available_gb = read_positive_float("Available storage (GB): ")
    speed_mbps = read_positive_float("Transfer speed (Mbps): ")

    base_mb = 0.0
    i = 1
    while i <= num_files:
        size_mb = read_positive_float(f"Size of file {i} (MB): ")
        base_mb += size_mb
        i += 1

    total_mb = base_mb * copies
    total_gb = total_mb / 1024.0
    seconds = (total_mb * 8.0) / speed_mbps

    if seconds < 60:
        category = "short"
    elif seconds <= 600:
        category = "moderate"
    else:
        category = "long"

    print()
    print(f"Total size (MB): {total_mb:.2f}")
    print(f"Estimated time (seconds): {seconds:.2f}")
    print(f"Transfer category: {category}")

    if total_gb <= available_gb:
        remaining_gb = available_gb - total_gb
        print("Storage result: FITS")
        print(f"Remaining GB: {remaining_gb:.2f}")
        if remaining_gb < 0.1 * available_gb:
            print("Warning: low remaining storage (under 10% of available space).")
    else:
        shortfall_gb = total_gb - available_gb
        print("Storage result: DOES NOT FIT")
        print(f"Shortfall GB: {shortfall_gb:.2f}")


if __name__ == "__main__":
    main()