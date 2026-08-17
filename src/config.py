from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
OUTPUT_DIR = ROOT / "outputs"

PRIMARY_FILE = RAW_DIR / "ab_data.csv"
COUNTRY_FILE = RAW_DIR / "countries.csv"

ALPHA = 0.05
POWER = 0.80
MIN_PRACTICAL_LIFT = 0.005  # 0.5 percentage points
