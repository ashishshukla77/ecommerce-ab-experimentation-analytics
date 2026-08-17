from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {
    "user_id", "timestamp", "group", "landing_page", "converted"
}

def load_ab_data(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}. Put ab_data.csv in data/raw/."
        )
    df = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df

def load_country_data(path: str | Path) -> pd.DataFrame | None:
    path = Path(path)
    if not path.exists():
        return None
    df = pd.read_csv(path)
    if "user_id" not in df.columns:
        raise ValueError("countries.csv must contain user_id.")
    return df
