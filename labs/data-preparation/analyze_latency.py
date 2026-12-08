import csv
from pathlib import Path

data_path = Path(__file__).with_name("response_times.csv")

with data_path.open(newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    response_times_ms = [
        int(row["duration_ms"])
        for row in reader
    ]

print(f"Response times: {response_times_ms}")
print(f"Total measurements: {len(response_times_ms)}")

if not response_times_ms:
    raise ValueError("The dataset must contain at least one measurement.")

if any(duration < 0 for duration in response_times_ms):
    raise ValueError("Response times cannot be negative.")

average_ms = sum(response_times_ms) / len(response_times_ms)

print(f"Average response time: {average_ms:.2f} ms")
print(f"Minimum response time: {min(response_times_ms)} ms")
print(f"Maximum response time: {max(response_times_ms)} ms")