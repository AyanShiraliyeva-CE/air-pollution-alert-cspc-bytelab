import pandas as pd
from src.settings import HIGH, MEDIUM


DAILY_KEYS = ["station", "month", "day_type"]


def prepare_daily_data(df, min_hours=18):
    data = df.dropna(subset=["PM25"]).copy()

    data["datetime"] = data["datetime"].dt.normalize()

    daily = data.groupby(
        ["station", "datetime", "month", "day_type"]
    )["PM25"].agg(["mean", "count"]).reset_index()

    daily = daily.rename(columns={
        "mean": "PM25",
        "count": "valid_hours"
    })

    daily = daily[daily["valid_hours"] >= min_hours]

    return daily


def add_exceedance(df, threshold):
    data = df.dropna(subset=["PM25"]).copy()
    data["exceed"] = data["PM25"] > threshold
    return data


def split_by_time(df, split_year):
    train = df[df["datetime"].dt.year < split_year]
    test = df[df["datetime"].dt.year >= split_year]
    return train, test


def build_risk_calendar(train_df, threshold, keys=DAILY_KEYS):
    data = add_exceedance(train_df, threshold)

    calendar = data.groupby(keys)["exceed"].mean().reset_index()
    calendar = calendar.rename(columns={
        "exceed": "exceed_share"
    })

    counts = data.groupby(keys)["exceed"].count().reset_index()
    counts = counts.rename(columns={
        "exceed": "n_days"
    })

    calendar = calendar.merge(counts, on=keys)

    return calendar


def warn(calendar, station=None, day_type=None, month=None):
    row = calendar.copy()

    if station is not None:
        row = row[row["station"] == station]

    if day_type is not None:
        row = row[row["day_type"] == day_type]

    if month is not None:
        row = row[row["month"] == month]

    if row.empty:
        return "No data for this combination"

    if len(row) > 1:
        return "Please specify station, day type and month"

    share = row["exceed_share"].iloc[0]
    percent = round(share * 100)

    if share >= HIGH:
        return f"High risk ({percent}% of similar days exceeded the threshold)"
    elif share >= MEDIUM:
        return f"Medium risk ({percent}% of similar days exceeded the threshold)"
    else:
        return f"Low risk ({percent}% of similar days exceeded the threshold)"
