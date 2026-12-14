from pathlib import Path

import pandas as pd

from src.analysis import hourly_profile
from src.data_utils import clean_data, load_all_stations
from src.visualize import (
    plot_hourly_profile,
    plot_qq,
    plot_risk_heatmap,
    plot_station_comparison,
)


def main(raw_dir, tables_dir, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    df = clean_data(load_all_stations(raw_dir))

    # Descriptive analysis of hourly PM2.5 data
    plot_hourly_profile(
        hourly_profile(df),
        out / "hourly_profile.png",
    )
    plot_qq(df, out / "qq_plot.png")

    # Daily risk calendar
    calendar = pd.read_csv(
        Path(tables_dir) / "calendar_station_daytype_month.csv"
    )

    plot_risk_heatmap(
        calendar,
        out / "risk_heatmap.png",
    )
    plot_station_comparison(
        calendar,
        out / "station_comparison.png",
    )


if __name__ == "__main__":
    main("data/raw", "results/tables", "results/figures")
