import pandas as pd
from .statistics import two_proportion_test, decision

def overall_experiment(df: pd.DataFrame, alpha=0.05, min_practical_lift=0.005) -> dict:
    control = df[df["group"] == "control"]
    treatment = df[df["group"] == "treatment"]

    result = two_proportion_test(
        control_converted=int(control["converted"].sum()),
        control_total=len(control),
        treatment_converted=int(treatment["converted"].sum()),
        treatment_total=len(treatment),
        alpha=alpha,
    )
    result.update({
        "control_n": len(control),
        "treatment_n": len(treatment),
        "control_converted": int(control["converted"].sum()),
        "treatment_converted": int(treatment["converted"].sum()),
        "decision": decision(result, min_practical_lift, alpha),
        "practical_lift_threshold": min_practical_lift,
    })
    return result

def experiment_quality_report(raw_df: pd.DataFrame, clean_df: pd.DataFrame) -> dict:
    return {
        "raw_rows": int(len(raw_df)),
        "raw_unique_users": int(raw_df["user_id"].nunique()),
        "clean_rows": int(len(clean_df)),
        "clean_unique_users": int(clean_df["user_id"].nunique()),
        "removed_rows": int(len(raw_df) - len(clean_df)),
    }
