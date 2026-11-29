response_times_ms = [80, 100, 120, 160]
slow_count = 0

for duration in response_times_ms:
    if duration >= 100:
        slow_count += 1

print(slow_count)