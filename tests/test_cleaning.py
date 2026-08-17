from src.cleaning import validate_raw, clean_experiment

def test_quality_flags_mismatch_and_duplicate(raw_df):
    q = validate_raw(raw_df)
    assert q["assignment_exposure_mismatches"] == 2
    assert q["unique_users"] == 8

def test_cleaning_removes_mismatch(raw_df):
    clean = clean_experiment(raw_df)
    assert len(clean) == 6
    assert clean["user_id"].nunique() == 6
    assert ((clean["group"] == "control") == (clean["landing_page"] == "old_page")).all()
