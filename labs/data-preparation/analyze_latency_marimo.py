import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import csv
    from pathlib import Path
    import marimo as mo

    return Path, csv, mo


@app.cell
def _(mo):
    mo.md("""
    # Response time analysis

    Load and validate synthetic CSV data, then calculate summary statistics.
    Move the slider to change the slow-response threshold.
    The slow-response count updates automatically.
    """)
    return


@app.cell
def _(Path, csv):
    data_path = Path("labs/data-preparation/response_times.csv")
    with data_path.open(newline="", encoding="utf-8") as _file:
        response_times_ms = [int(_row["duration_ms"]) for _row in csv.DictReader(_file)]

    if not response_times_ms:
        raise ValueError("The dataset must contain at least one measurement.")
    if any(_duration < 0 for _duration in response_times_ms):
        raise ValueError("Response times cannot be negative.")
    return (response_times_ms,)


@app.cell
def _(calculate_average, response_times_ms):
    average_ms = calculate_average(response_times_ms)
    print(f"Response times: {response_times_ms}")
    print(f"Total measurements: {len(response_times_ms)}")
    print(f"Average response time: {average_ms:.2f} ms")
    print(f"Minimum response time: {min(response_times_ms)} ms")
    print(f"Maximum response time: {max(response_times_ms)} ms")
    return


@app.cell
def _(threshold_slider):
    threshold_ms = threshold_slider.value
    return (threshold_ms,)


@app.cell
def _(response_times_ms, threshold_ms):
    slow_count = sum(_duration > threshold_ms for _duration in response_times_ms)
    print(f"Slow responses (> {threshold_ms} ms): {slow_count}")
    return


@app.cell
def _():
    print("My first edited marimo cell")
    return


@app.cell
def _(mo):
    mo.md("""
    ## About the data

    This notebook analyzes **synthetic response times**.
    All durations are measured in milliseconds.
    """)
    return


@app.cell
def _():
    example_duration_ms = 500
    return (example_duration_ms,)


@app.cell
def _(example_duration_ms):
    print(example_duration_ms / 1000)
    return


@app.cell
def _(mo):
    threshold_slider = mo.ui.slider(
        start=0,
        stop=200,
        step=10,
        value=100,
        label="Slow response threshold (ms)",
    )
    threshold_slider
    return (threshold_slider,)


@app.cell
def _(mo, response_times_ms):
    mo.ui.table({"duration_ms": response_times_ms})
    return


@app.cell
def _(response_times_ms):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    ax.bar(range(1, len(response_times_ms) + 1), response_times_ms)
    ax.set_xlabel("Measurement number")
    ax.set_ylabel("Response time (ms)")
    ax.set_xticks(range(1, len(response_times_ms) + 1))
    fig
    return


@app.cell
def _():
    from latency_stats import calculate_average

    return (calculate_average,)


@app.cell
def _(calculate_average):
    calculate_average([10, 20])
    return


if __name__ == "__main__":
    app.run()
