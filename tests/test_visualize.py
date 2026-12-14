import pandas as pd

from src.visualize import plot_risk_heatmap, plot_station_comparison


def make_calendar():
    rows = []
    for station in ["A", "B"]:
        for month in [1, 7]:
            for day_type in ["weekday", "weekend"]:
                rows.append([station, month, day_type, 0.5, 10])

    return pd.DataFrame(
        rows,
        columns=[
            "station",
            "month",
            "day_type",
            "exceed_share",
            "n_days"
        ]
    )


def test_heatmap_file_is_created(tmp_path):
    path = tmp_path / "heatmap.png"
    plot_risk_heatmap(make_calendar(), path)
    assert path.exists()


def test_station_comparison_file_is_created(tmp_path):
    path = tmp_path / "stations.png"
    plot_station_comparison(make_calendar(), path)
    assert path.exists()