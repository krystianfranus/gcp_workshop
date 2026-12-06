import csv
import tempfile
import unittest
from pathlib import Path

from prepare_latency import prepare_latency


class TestPrepareLatency(unittest.TestCase):
    def test_normalizes_whitespace(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "raw.csv"
            output_path = Path(directory) / "clean.csv"
            input_path.write_text("duration_ms\n 100 \n", encoding="utf-8")

            prepare_latency(input_path, output_path)

            with output_path.open(newline="", encoding="utf-8") as file:
                rows = list(csv.reader(file))

            self.assertEqual(rows, [["duration_ms"], ["100"]])

    def test_rejects_missing_value(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "raw.csv"
            output_path = Path(directory) / "clean.csv"
            input_path.write_text("duration_ms\nNA\n80\n", encoding="utf-8")

            prepare_latency(input_path, output_path)

            with output_path.open(newline="", encoding="utf-8") as file:
                rows = list(csv.reader(file))

            self.assertEqual(rows, [["duration_ms"], ["80"]])

    def test_rejects_invalid_header(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "raw.csv"
            output_path = Path(directory) / "clean.csv"
            input_path.write_text("wrong_column\n80\n", encoding="utf-8")

            with self.assertRaises(ValueError):
                prepare_latency(input_path, output_path)

            self.assertFalse(output_path.exists())