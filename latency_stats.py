def calculate_average(durations_ms):
    if not durations_ms:
        raise ValueError("At least one measurement is required.")
    return sum(durations_ms) / len(durations_ms)