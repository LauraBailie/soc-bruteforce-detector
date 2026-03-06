from collections import defaultdict
import re

log_file = "auth.log"

failed_attempts = defaultdict(int)

with open(log_file, "r") as file:
    for line in file:

        if "Failed password" in line:

            ip_match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)

            if ip_match:
                ip = ip_match.group(1)
                failed_attempts[ip] += 1


print("\nSOC Brute Force Detection Report\n")

for ip, attempts in failed_attempts.items():

    if attempts >= 3:
        print(f"ALERT: Possible brute force attack from {ip} ({attempts} attempts)")