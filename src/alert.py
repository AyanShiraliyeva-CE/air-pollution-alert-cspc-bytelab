import pandas as pd

from src.risk import warn


calendar = pd.read_csv("results/tables/calendar_station_daytype_month.csv")

stations = sorted(calendar["station"].unique())

print("Available stations:")
print(", ".join(stations))

station = input("Enter station name: ").strip()
day_type = input("Enter day type (weekday/weekend): ").strip().lower()

try:
    month = int(input("Enter month (1-12): "))

    if station not in stations:
        print("Unknown station")
    elif day_type not in ["weekday", "weekend"]:
        print("Invalid day type")
    elif month < 1 or month > 12:
        print("Invalid month")
    else:
        result = warn(
            calendar,
            station=station,
            day_type=day_type,
            month=month,
        )
        print(result)

except ValueError:
    print("Invalid month. Please enter a number.")
