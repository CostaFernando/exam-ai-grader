"""Recompute normalized grading errors from the published CSVs with Python 3."""

import csv
from pathlib import Path
from statistics import mean


RESULTS = Path(__file__).parent / "results"
MODELS = ("o4-mini-high", "gemini-2.5-pro", "gemini-2.5-flash")


def mean_absolute_error(rows, column):
    return mean(
        abs(float(row[column]) - float(row["True Grade Normalized"]))
        for row in rows
    )


def main():
    print("Dataset | Responses | Model | Direct MAE | Reviewed MAE")
    for path in sorted(RESULTS.glob("*.csv")):
        with path.open(encoding="utf-8", newline="") as source:
            rows = list(csv.DictReader(source))
        for model in MODELS:
            direct = mean_absolute_error(rows, f"{model} normalized grade")
            reviewed = mean_absolute_error(rows, f"{model}-review normalized grade")
            print(f"{path.stem.strip()} | {len(rows)} | {model} | {direct:.4f} | {reviewed:.4f}")


if __name__ == "__main__":
    main()
