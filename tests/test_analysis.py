import pandas as pd
import numpy as np
from src.analysis import hourly_profile, compare_day_types, check_normality


def test_hourly_mean_is_correct():
    df = pd.DataFrame({
        "day_type": ["weekday", "weekday", "weekend"],
        "hour": [8, 8, 8],
        "PM25": [10.0, 30.0, 50.0],
    })
    profile = hourly_profile(df)
    row = profile[(profile["day_type"] == "weekday") & (profile["hour"] == 8)]
    assert row["mean"].iloc[0] == 20.0
    assert row["count"].iloc[0] == 2



def test_effect_is_one_for_separated_samples():
    rows = []

    days = [
        ("2014-01-06", "weekday", 100.0),
        ("2014-01-07", "weekday", 110.0),
        ("2014-01-08", "weekday", 120.0),
        ("2014-01-04", "weekend", 10.0),
        ("2014-01-05", "weekend", 20.0),
    ]

    for date, day_type, value in days:
        for hour in range(18):
            rows.append({
                "station": "A",
                "datetime": pd.Timestamp(date) + pd.Timedelta(hours=hour),
                "day_type": day_type,
                "PM25": value,
            })

    df = pd.DataFrame(rows)
    result = compare_day_types(df)

    assert result["effect"] == 1.0


def test_skewed_data_is_not_normal():
    rng = np.random.default_rng(0)
    df = pd.DataFrame({"PM25": rng.exponential(scale=50.0, size=1000)})
    result = check_normality(df)
    assert result["p_raw"] < 0.001