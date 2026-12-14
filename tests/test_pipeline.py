from pathlib import Path

EXPECTED = [
    "results/tables/evaluation.csv",
    "results/tables/validation_variants.csv",
    "results/tables/stats.csv",
    "results/tables/calendar_station_month.csv",
    "results/tables/calendar_station_daytype_month.csv",
    "results/figures/hourly_profile.png",
    "results/figures/qq_plot.png",
    "results/figures/risk_heatmap.png",
    "results/figures/station_comparison.png",
]


def test_snakefile_lists_all_expected_outputs():
    text = Path("Snakefile").read_text()

    for path in EXPECTED:
        name = path.split("/")[-1]
        assert name in text
