import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
SOURCE = PROJECT_DIR / "data" / "source.csv"


def load_results():
    results = []
    with SOURCE.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            row["round"] = int(row["round"])
            row["grid"] = int(row["grid"])
            row["points"] = int(row["points"])
            # Пустое место означает, что числовой позиции в итоговом протоколе нет.
            row["finish"] = int(row["finish"]) if row["finish"] else None
            results.append(row)
    return results
