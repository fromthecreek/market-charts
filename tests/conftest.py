import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

ROOT = Path(__file__).resolve().parents[1]
# The example scripts import a small helper module that lives next to them.
sys.path.insert(0, str(ROOT / "examples"))
