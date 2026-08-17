import json
import pandas as pd

from .config import PRIMARY_FILE, COUNTRY_FILE, OUTPUT_DIR, ALPHA, MIN_PRACTICAL_LIFT
from .io_utils import load_ab_data, load_country_data
from .cleaning import validate_raw, clean_experiment
from .analysis import overall_experiment, experiment_quality_report
from .segmentation import country_diagnostics
from .statistics import sample_size_per_arm

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    raw = load_ab_data(PRIMARY_FILE)
    quality = validate_raw(raw)
    clean = clean_experiment(raw)

    result = overall_experiment(clean, alpha=ALPHA, min_practical_lift=MIN_PRACTICAL_LIFT)
    quality.update(experiment_quality_report(raw, clean))

    planning_n = sample_size_per_arm(
        baseline_rate=result["control_rate"],
        absolute_lift=MIN_PRACTICAL_LIFT,
        alpha=ALPHA,
        power=0.80,
    )

    summary = {
        "data_quality": quality,
        "experiment": result,
        "planning_sample_size_per_arm_for_threshold": planning_n,
    }

    pd.DataFrame([result]).to_csv(OUTPUT_DIR / "experiment_summary.csv", index=False)

    country_df = load_country_data(COUNTRY_FILE)
    if country_df is not None:
        country_results = country_diagnostics(clean, country_df)
        country_results.to_csv(OUTPUT_DIR / "segment_results.csv", index=False)

    with open(OUTPUT_DIR / "experiment_report.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("=" * 60)
    print("E-COMMERCE A/B EXPERIMENT REPORT")
    print("=" * 60)
    print(f"Clean users:       {len(clean):,}")
    print(f"Control rate:      {result['control_rate']:.4%}")
    print(f"Treatment rate:    {result['treatment_rate']:.4%}")
    print(f"Absolute lift:     {result['absolute_lift']:.4%}")
    print(f"Relative lift:     {result['relative_lift']:.2%}")
    print(f"95% CI:            [{result['ci_low']:.4%}, {result['ci_high']:.4%}]")
    print(f"p-value:           {result['p_value']:.6g}")
    print(f"Decision:          {result['decision']}")
    print(f"Planning n/arm:    {planning_n:,}")
    print("=" * 60)

if __name__ == "__main__":
    main()
