def read_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input: enter a whole number greater than zero.")
            continue
        if value <= 0:
            print("Invalid input: value must be greater than zero.")
            continue
        return value


def read_positive_float(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Invalid input: enter a valid number greater than zero.")
            continue
        if value <= 0:
            print("Invalid input: value must be greater than zero.")
            continue
        return value


def main():
    print("=== Backup Estimator ===")
    number_of_files = read_positive_int("Number of files: ")
    available_gb = read_positive_float("Available storage (GB): ")
    speed_mbps = read_positive_float("Transfer speed (Mbps): ")

    total_mb = 0.0
    for file_number in range(1, number_of_files + 1):
        file_mb = read_positive_float(f"Size of file {file_number} (MB): ")
        total_mb += file_mb

    total_gb = total_mb / 1024
    transfer_seconds = (total_mb * 8) / speed_mbps

    print(f"\nTotal size (MB): {total_mb:.2f}")
    print(f"Estimated time (seconds): {transfer_seconds:.2f}")

    if total_gb <= available_gb:
        remaining_gb = available_gb - total_gb
        print("Storage result: FITS")
        print(f"Remaining GB: {remaining_gb:.2f}")
    else:
        shortfall_gb = total_gb - available_gb
        print("Storage result: DOES NOT FIT")
        print(f"Shortfall GB: {shortfall_gb:.2f}")

    if transfer_seconds < 60:
        print("Transfer category: short")
    elif transfer_seconds <= 600:
        print("Transfer category: moderate")
    else:
        print("Transfer category: long")


if __name__ == "__main__":
    main()