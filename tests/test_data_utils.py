import pandas as pd

from src.data_utils import clean_data


def make_raw():
    rows = [
        [2014, 1, 4, 0, 50.0, 60.0, 5.0, 40.0, 800.0, 30.0, "A"],
        [2014, 1, 4, 0, 50.0, 60.0, 5.0, 40.0, 800.0, 30.0, "A"],
        [2014, 1, 6, 8, -5.0, 60.0, 5.0, 40.0, 800.0, 30.0, "A"],
    ]
    columns = ["year", "month", "day", "hour", "PM2.5", "PM10", "SO2",
               "NO2", "CO", "O3", "station"]
    return pd.DataFrame(rows, columns=columns)


def test_saturday_is_weekend():
    df = clean_data(make_raw())
    saturday = df[df["datetime"] == "2014-01-04 00:00"]
    assert saturday["day_type"].iloc[0] == "weekend"


def test_monday_is_weekday():
    df = clean_data(make_raw())
    monday = df[df["datetime"] == "2014-01-06 08:00"]
    assert monday["day_type"].iloc[0] == "weekday"


def test_duplicates_are_removed():
    df = clean_data(make_raw())
    assert len(df) == 2


def test_negative_pm25_becomes_nan():
    df = clean_data(make_raw())
    assert df["PM25"].isna().sum() == 1
    assert (df["PM25"].dropna() >= 0).all()