THRESHOLD = 75
SPLIT_YEAR = 2016
CUT = 0.5

VARIANTS = {
    "station_month": ["station", "month"],
    "station_daytype_month": ["station", "day_type", "month"]
}

HIGH = 0.5
MEDIUM = 0.35

VAL_YEAR = 2015

QUANTILES = [0.5, 0.75]

ABLATION = {
    "month": ["month"],
    "station_month": ["station", "month"],
    "month_daytype": ["month", "day_type"],
    "station_daytype_month": ["station", "day_type", "month"]
}