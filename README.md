# E-commerce Experimentation & Conversion Analytics

End-to-end student-level A/B testing project for evaluating whether a new e-commerce landing page changes conversion.

## Business question

**Should the new landing page be rolled out based on conversion evidence?**

The project follows a defensible experimentation workflow:

1. Data quality and experiment integrity checks
2. Control/treatment KPI calculation
3. Absolute and relative conversion lift
4. Two-proportion z-test
5. 95% confidence interval for the treatment-control difference
6. Practical-significance assessment
7. Optional country-level diagnostic analysis
8. Business recommendation: launch / do not launch / inconclusive
9. Power/sample-size planning
10. Reproducible outputs and tests

## Dataset

This project is designed for the commonly used Udacity e-commerce A/B testing dataset (`ab_data.csv`) with fields:

- `user_id`
- `timestamp`
- `group` (`control` / `treatment`)
- `landing_page` (`old_page` / `new_page`)
- `converted` (0/1)

The public dataset is commonly reported as **294,478 rows and 290,584 unique users** before experiment-integrity cleaning. Public analyses also report mismatches between assigned group and landing page, which this repository explicitly checks rather than silently ignoring.

Dataset reference:
- Kaggle: https://www.kaggle.com/datasets/ahmedmohameddawoud/ecommerce-ab-testing/data
- The original Udacity-style file is also widely mirrored as `ab_data.csv`.

**Do not commit the raw dataset to GitHub unless its license/redistribution terms permit it.** Place it locally at:

```text
data/raw/ab_data.csv
```

Optional country file:

```text
data/raw/countries.csv
```

## Quick start

### 1. Create environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 2. Install

```bash
pip install -r requirements.txt
```

### 3. Put data in `data/raw/`

Required:

```text
data/raw/ab_data.csv
```

Optional:

```text
data/raw/countries.csv
```

### 4. Run

```bash
python -m src.pipeline
```

Outputs are written to:

```text
outputs/
```

Main files:

- `experiment_summary.csv`
- `segment_results.csv` (if country data is supplied)
- `experiment_report.json`

### 5. Run tests

```bash
pytest -q
```

## Methodology

### Experiment integrity

Rows are retained only when assignment and exposure are consistent:

- control → old_page
- treatment → new_page

Duplicate `user_id` records are removed after integrity filtering, keeping the first observation by timestamp. This avoids counting the same user more than once.

### Primary KPI

```text
Conversion rate = converted users / eligible users
```

### Treatment effect

```text
Absolute lift = treatment conversion - control conversion

Relative lift = (treatment conversion / control conversion) - 1
```

### Statistical test

Two-sided two-proportion z-test:

```text
H0: p_treatment = p_control
H1: p_treatment != p_control
alpha = 0.05
```

The project reports the z-statistic, p-value, and 95% confidence interval for the treatment-control conversion-rate difference.

### Practical significance

Statistical significance is not treated as sufficient for a rollout decision. The configurable minimum practically meaningful lift is **0.5 percentage points** by default. This is an explicit project assumption, not a claim about a real company's economics.

Decision logic:

- statistically significant + lift meets threshold → `LAUNCH`
- statistically significant + lift below threshold → `DO NOT LAUNCH`
- not statistically significant → `INCONCLUSIVE`

The exact result is generated from the supplied dataset; no result is hard-coded.

## Power / sample-size planning

The project also estimates required sample size per arm for a two-proportion test using:

- baseline conversion rate
- target absolute lift
- alpha = 0.05
- power = 0.80

This is planning analysis, not evidence that the original experiment was powered to a particular target.

## Country analysis

If `countries.csv` is available, the pipeline produces country-level:

- sample size
- conversion rate
- absolute lift
- p-value

Country analysis is treated as **diagnostic**, not as proof of causal effects within every subgroup. We deliberately avoid running dozens of uncontrolled subgroup tests.

## Project structure

```text
ecommerce-ab-experimentation-analytics/
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── Makefile
├── data/
│   ├── raw/
│   │   └── README.md
│   └── processed/
│       └── .gitkeep
├── docs/
│   ├── assumptions.md
│   ├── methodology.md
│   ├── limitations.md
│   ├── interview_guide.md
│   └── source_reference.md
├── notebooks/
│   └── 01_ab_experiment_analysis.ipynb
├── sql/
│   ├── 01_data_quality.sql
│   ├── 02_experiment_metrics.sql
│   └── 03_country_diagnostics.sql
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── io_utils.py
│   ├── cleaning.py
│   ├── statistics.py
│   ├── segmentation.py
│   ├── analysis.py
│   └── pipeline.py
├── tests/
│   ├── conftest.py
│   ├── test_cleaning.py
│   └── test_statistics.py
└── outputs/
    └── .gitkeep
```

## Interview-defensible takeaways

Be able to explain:

- Why conversion is the primary KPI
- Why assignment/exposure mismatches are removed
- Why duplicate users matter
- Why a two-proportion z-test is appropriate
- What a p-value means
- What a confidence interval tells us
- Statistical vs practical significance
- Why subgroup analysis is diagnostic
- Why we do not claim causality beyond the experiment design/data quality
- Why the recommendation depends on both effect size and uncertainty

## Important honesty rule

The repository deliberately **does not contain fabricated experiment results**. Run the pipeline on the actual dataset before putting any numeric outcome, lift, p-value, or recommendation on a resume.
