import pandas as pd

def validate_raw(df: pd.DataFrame) -> dict:
    return {
        "rows": int(len(df)),
        "unique_users": int(df["user_id"].nunique()),
        "missing_cells": int(df.isna().sum().sum()),
        "duplicate_user_rows": int(df["user_id"].duplicated().sum()),
        "assignment_exposure_mismatches": int((
            ~(
                ((df["group"] == "control") & (df["landing_page"] == "old_page"))
                | ((df["group"] == "treatment") & (df["landing_page"] == "new_page"))
            )
        ).sum()),
    }

def clean_experiment(df: pd.DataFrame) -> pd.DataFrame:
    work = df.copy()
    work["timestamp"] = pd.to_datetime(work["timestamp"], errors="coerce")
    work = work.dropna(subset=["timestamp", "user_id", "group", "landing_page", "converted"])

    valid = (
        ((work["group"] == "control") & (work["landing_page"] == "old_page"))
        | ((work["group"] == "treatment") & (work["landing_page"] == "new_page"))
    )
    work = work.loc[valid].copy()

    work["converted"] = pd.to_numeric(work["converted"], errors="coerce")
    work = work[work["converted"].isin([0, 1])].copy()

    work = work.sort_values(["user_id", "timestamp"])
    work = work.drop_duplicates(subset="user_id", keep="first")

    return work.reset_index(drop=True)
