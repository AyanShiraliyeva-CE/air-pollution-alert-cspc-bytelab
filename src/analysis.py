import numpy as np
from scipy.stats import mannwhitneyu, shapiro


def hourly_profile(df):
    grouped = df.groupby(["day_type", "hour"])["PM25"]
    profile = grouped.agg(["mean", "std", "count"]).reset_index()
    profile["ci95"] = 1.96 * profile["std"] / np.sqrt(profile["count"])
    return profile


def compare_day_types(df):
    d = df.dropna(subset=["PM25"]).copy()
    d["date"] = d["datetime"].dt.date

    daily = d.groupby(
        ["station", "date", "day_type"]
    )["PM25"].agg(["mean", "count"]).reset_index()

    daily = daily[daily["count"] >= 18]

    weekday = daily.loc[daily["day_type"] == "weekday", "mean"]
    weekend = daily.loc[daily["day_type"] == "weekend", "mean"]

    if len(weekday) == 0 or len(weekend) == 0:
        raise ValueError("Both weekday and weekend data are required")

    u_statistic, p_value = mannwhitneyu(
        weekday, weekend, alternative="two-sided"
    )

    effect = 2 * u_statistic / (len(weekday) * len(weekend)) - 1

    return {
        "n_weekday": len(weekday),
        "n_weekend": len(weekend),
        "median_weekday": weekday.median(),
        "median_weekend": weekend.median(),
        "u": u_statistic,
        "p": p_value,
        "effect": effect,
    }


def check_normality(df, n=5000, seed=0):
    values = df["PM25"].dropna()
    values = values[values >= 0]

    sample = values.sample(min(n, len(values)), random_state=seed)

    if len(sample) < 3:
        raise ValueError("At least 3 PM2.5 values are required")

    stat_raw, p_raw = shapiro(sample)
    stat_log, p_log = shapiro(np.log1p(sample))

    return {
        "n": len(sample),
        "stat_raw": stat_raw,
        "p_raw": p_raw,
        "stat_log": stat_log,
        "p_log": p_log,
    }
