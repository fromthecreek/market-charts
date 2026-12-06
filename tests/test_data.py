import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
SOURCES = (DATA / "SOURCES.md").read_text()


def test_every_csv_has_rows_and_a_source_line():
    files = sorted(DATA.glob("*.csv"))
    assert len(files) >= 7
    for path in files:
        with path.open(newline="") as f:
            rows = list(csv.reader(f))
        assert len(rows) > 100, path.name
        assert path.name in SOURCES, f"{path.name} is not listed in data/SOURCES.md"
