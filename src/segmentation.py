import pandas as pd
from scipy.stats import fisher_exact

def country_diagnostics(df: pd.DataFrame, country_df: pd.DataFrame) -> pd.DataFrame:
    merged = df.merge(country_df[["user_id", "country"]], on="user_id", how="left")
    rows = []

    for country, g in merged.dropna(subset=["country"]).groupby("country"):
        c = g[g["group"] == "control"]
        t = g[g["group"] == "treatment"]
        if len(c) == 0 or len(t) == 0:
            continue

        c_rate = c["converted"].mean()
        t_rate = t["converted"].mean()
        table = [
            [int(t["converted"].sum()), int(len(t) - t["converted"].sum())],
            [int(c["converted"].sum()), int(len(c) - c["converted"].sum())],
        ]
        _, p_value = fisher_exact(table)

        rows.append({
            "country": country,
            "control_n": len(c),
            "treatment_n": len(t),
            "control_conversion": c_rate,
            "treatment_conversion": t_rate,
            "absolute_lift": t_rate - c_rate,
            "p_value_fisher": p_value,
        })

    return pd.DataFrame(rows).sort_values("treatment_n", ascending=False)
