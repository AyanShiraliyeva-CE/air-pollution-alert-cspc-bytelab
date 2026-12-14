TABLES = "results/tables"
FIGURES = "results/figures"


rule all:
    input:
        f"{TABLES}/evaluation.csv",
        f"{TABLES}/validation_variants.csv",
        f"{TABLES}/stats.csv",
        f"{TABLES}/calendar_station_month.csv",
        f"{TABLES}/calendar_station_daytype_month.csv",
        f"{FIGURES}/hourly_profile.png",
        f"{FIGURES}/qq_plot.png",
        f"{FIGURES}/risk_heatmap.png",
        f"{FIGURES}/station_comparison.png",


rule tables:
    input:
        raw="data/raw",
        code=[
            "src/settings.py",
            "src/data_utils.py",
            "src/analysis.py",
            "src/risk.py",
            "src/evaluate.py",
            "src/make_tables.py",
        ],
    output:
        f"{TABLES}/evaluation.csv",
        f"{TABLES}/validation_variants.csv",
        f"{TABLES}/stats.csv",
        f"{TABLES}/calendar_station_month.csv",
        f"{TABLES}/calendar_station_daytype_month.csv",
    params:
        out=TABLES,
    shell:
        "python -m src.make_tables"


rule figures:
    input:
        raw="data/raw",
        calendar=f"{TABLES}/calendar_station_daytype_month.csv",
        code=[
            "src/data_utils.py",
            "src/analysis.py",
            "src/visualize.py",
            "src/make_figures.py",
        ],
    output:
        f"{FIGURES}/hourly_profile.png",
        f"{FIGURES}/qq_plot.png",
        f"{FIGURES}/risk_heatmap.png",
        f"{FIGURES}/station_comparison.png",
    shell:
        "python -m src.make_figures"
