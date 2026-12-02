from collections import Counter
from pathlib import Path

# Configuration
FAILED_LOGIN_THRESHOLD = 5
LOG_FILE = Path(__file__).parent / "sample_logs.txt"


def analyze_logs(filename):
    successful_logins = 0
    failed_logins = 0
    failed_ips = Counter()

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()

            # Skip malformed log entries
            if len(parts) != 5:
                continue

            status = parts[2]
            ip_address = parts[4].replace("ip=", "")

            if status == "SUCCESS":
                successful_logins += 1

            elif status == "FAILED":
                failed_logins += 1
                failed_ips[ip_address] += 1

    # Identify potentially suspicious IP addresses
    suspicious_ips = {
        ip: count
        for ip, count in failed_ips.items()
        if count >= FAILED_LOGIN_THRESHOLD
    }

    # Generate security report
    print("=== SECURITY LOG ANALYSIS ===")
    print(f"Total login attempts: "
          f"{successful_logins + failed_logins}")
    print(f"Successful logins: {successful_logins}")
    print(f"Failed logins: {failed_logins}")

    print("\nFailed attempts by IP address:")

    for ip, count in failed_ips.most_common():
        print(f"{ip}: {count}")

    print("\n=== SECURITY ALERTS ===")

    if suspicious_ips:
        for ip, count in suspicious_ips.items():
            print(f"[ALERT] Potential brute-force activity")
            print(f"Source IP: {ip}")
            print(f"Failed attempts: {count}")
    else:
        print("No suspicious activity detected.")


def main():
    try:
        analyze_logs(LOG_FILE)
    except FileNotFoundError:
        print("Error: Log file could not be found.")


if __name__ == "__main__":
    main()
