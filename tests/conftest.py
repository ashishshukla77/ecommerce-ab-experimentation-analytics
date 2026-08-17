import pandas as pd
import pytest

@pytest.fixture
def raw_df():
    return pd.DataFrame({
        "user_id": [1,2,3,4,5,6,7,8],
        "timestamp": pd.to_datetime([
            "2026-01-01 09:00", "2026-01-01 09:01", "2026-01-01 09:02", "2026-01-01 09:03",
            "2026-01-01 09:04", "2026-01-01 09:05", "2026-01-01 09:06", "2026-01-01 09:07"
        ]),
        "group": ["control","control","treatment","treatment","control","treatment","treatment","control"],
        "landing_page": ["old_page","old_page","new_page","new_page","new_page","new_page","old_page","old_page"],
        "converted": [0,1,1,0,1,1,0,0],
    })
