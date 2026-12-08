import csv
from pathlib import Path

from latency_stats import calculate_average


def prepare_latency(input_path, output_path):
    """Validate a CSV, save accepted durations, and print summary metrics."""
    input_path = Path(input_path)
    output_path = Path(output_path)
    if input_path.resolve() == output_path.resolve():
        raise ValueError("Input and output paths must be different.")

    input_count = 0
    rejected_count = 0
    accepted_durations = []

    with input_path.open(newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        if next(reader, None) != ["duration_ms"]:
            raise ValueError("Expected exactly one column named duration_ms.")

        for row in reader:
            input_count += 1
            if len(row) != 1:
                raise ValueError(
                    f"Expected one field in the record ending on line {reader.line_num}."
                )

            raw_value = row[0].strip()
            try:
                duration_ms = int(raw_value)
            except ValueError:
                rejected_count += 1
                continue

            if duration_ms < 0:
                rejected_count += 1
                continue

            accepted_durations.append(duration_ms)

    # Validate all input before opening the output file for writing.
    average_ms = calculate_average(accepted_durations)

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["duration_ms"])
        writer.writerows([duration] for duration in accepted_durations)

    print(f"Input rows: {input_count}")
    print(f"Accepted rows: {len(accepted_durations)}")
    print(f"Rejected rows: {rejected_count}")
    print(f"Average response time: {average_ms:.2f} ms")


if __name__ == "__main__":
    project_dir = Path(__file__).resolve().parent
    prepare_latency(
        project_dir / "response_times_raw.csv",
        project_dir / "response_times_clean.csv",
    )
