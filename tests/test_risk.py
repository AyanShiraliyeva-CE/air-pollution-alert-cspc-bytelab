import pandas as pd

from src.risk import (
    add_exceedance,
    split_by_time,
    build_risk_calendar,
    prepare_daily_data,
    warn,
)


def test_nan_is_dropped_not_counted_as_exceedance():
    df = pd.DataFrame({"PM25": [100.0, None, 10.0]})
    result = add_exceedance(df, 75)

    assert len(result) == 2
    assert result["exceed"].tolist() == [True, False]


def test_train_and_test_do_not_overlap():
    df = pd.DataFrame({
        "datetime": pd.to_datetime([
            "2014-05-01",
            "2015-12-31",
            "2016-01-01",
            "2017-02-01",
        ]),
    })

    train, test = split_by_time(df, 2016)

    assert train["datetime"].max() < test["datetime"].min()
    assert len(train) == 2
    assert len(test) == 2


def test_daily_data_requires_at_least_18_valid_hours():
    dates_18 = pd.date_range("2020-01-01", periods=18, freq="h")
    dates_17 = pd.date_range("2020-01-02", periods=17, freq="h")

    df = pd.DataFrame({
        "datetime": list(dates_18) + list(dates_17),
        "station": ["A"] * 35,
        "month": [1] * 35,
        "day_type": ["weekday"] * 35,
        "PM25": [10.0] * 18 + [20.0] * 17,
    })

    result = prepare_daily_data(df)

    assert len(result) == 1
    assert result["valid_hours"].iloc[0] == 18
    assert result["PM25"].iloc[0] == 10.0


def test_calendar_share_is_one_when_always_exceeded():
    df = pd.DataFrame({
        "station": ["A", "A", "A"],
        "month": [1, 1, 1],
        "day_type": ["weekday", "weekday", "weekday"],
        "PM25": [100.0, 120.0, 90.0],
    })

    calendar = build_risk_calendar(df, 75)

    assert calendar["exceed_share"].iloc[0] == 1.0
    assert calendar["n_days"].iloc[0] == 3


def test_warn_has_three_branches():
    calendar = pd.DataFrame({
        "station": ["A", "A", "A"],
        "month": [1, 2, 3],
        "day_type": ["weekday", "weekday", "weekday"],
        "exceed_share": [0.8, 0.4, 0.1],
        "n_days": [10, 10, 10],
    })

    assert warn(calendar, station="A", day_type="weekday", month=1).startswith("High")
    assert warn(calendar, station="A", day_type="weekday", month=2).startswith("Medium")
    assert warn(calendar, station="A", day_type="weekday", month=3).startswith("Low")
    assert warn(calendar, station="A", day_type="weekday", month=9) == "No data for this combination"


def test_calendar_can_use_month():
    df = pd.DataFrame({
        "station": ["A", "A"],
        "month": [1, 7],
        "day_type": ["weekday", "weekday"],
        "PM25": [100.0, 10.0],
    })

    calendar = build_risk_calendar(
        df, 75, ["station", "month", "day_type"]
    )

    assert len(calendar) == 2
    assert calendar["exceed_share"].tolist() == [1.0, 0.0]
