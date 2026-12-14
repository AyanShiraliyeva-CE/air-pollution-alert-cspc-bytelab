import matplotlib
from scipy import stats

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot_hourly_profile(profile, path):
    fig, ax = plt.subplots(figsize=(7, 4))

    for day_type, label in [("weekday", "Weekday"), ("weekend", "Weekend")]:
        part = profile[profile["day_type"] == day_type].sort_values("hour")

        if part.empty:
            continue

        ax.plot(part["hour"], part["mean"], label=label)
        ax.fill_between(
            part["hour"],
            part["mean"] - part["ci95"],
            part["mean"] + part["ci95"],
            alpha=0.2,
        )

    ax.set_xlabel("Hour of day")
    ax.set_ylabel("PM2.5 (µg/m³)")
    ax.set_xticks(range(0, 24, 2))
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)


def plot_qq(df, path):
    values = df["PM25"].dropna()

    fig, ax = plt.subplots(figsize=(6, 4))

    stats.probplot(values, dist="norm", plot=ax)

    ax.set_title("Q-Q Plot of PM2.5")
    ax.set_xlabel("Theoretical quantiles")
    ax.set_ylabel("Sample quantiles")

    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)


def plot_risk_heatmap(calendar, path):
    data = calendar.copy()
    data["exceed_days"] = data["exceed_share"] * data["n_days"]

    summary = data.groupby(
        ["month", "day_type"]
    ).agg(
        exceed_days=("exceed_days", "sum"),
        total_days=("n_days", "sum")
    )

    table = (summary["exceed_days"] / summary["total_days"]).unstack("day_type")
    table = table.reindex(
        index=range(1, 13),
        columns=["weekday", "weekend"]
    )

    fig, ax = plt.subplots(figsize=(6, 5))
    image = ax.imshow(table.values, aspect="auto", origin="lower")
    ax.set_xticks(range(2))
    ax.set_xticklabels(["Weekday", "Weekend"])
    ax.set_yticks(range(12))
    ax.set_yticklabels(range(1, 13))
    ax.set_xlabel("Day type")
    ax.set_ylabel("Month")
    fig.colorbar(image, ax=ax, label="Share of days above threshold")
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)


def plot_station_comparison(calendar, path):
    data = calendar.copy()
    data["exceed_days"] = data["exceed_share"] * data["n_days"]

    summary = data.groupby("station").agg(
        exceed_days=("exceed_days", "sum"),
        total_days=("n_days", "sum")
    )

    share = (summary["exceed_days"] / summary["total_days"]).sort_values()

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(share.index.astype(str), share.values)
    ax.set_xlabel("Share of days above threshold")
    ax.set_ylabel("Station")
    ax.set_xlim(0, 1)
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)