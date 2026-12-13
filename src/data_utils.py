import numpy as np
import pandas as pd


def load_all_stations(folder):
    files = [
        "PRSA_Data_Aotizhongxin_20130301-20170228.csv",
        "PRSA_Data_Changping_20130301-20170228.csv",
        "PRSA_Data_Dingling_20130301-20170228.csv",
        "PRSA_Data_Dongsi_20130301-20170228.csv",
        "PRSA_Data_Guanyuan_20130301-20170228.csv",
        "PRSA_Data_Gucheng_20130301-20170228.csv",
        "PRSA_Data_Huairou_20130301-20170228.csv",
        "PRSA_Data_Nongzhanguan_20130301-20170228.csv",
        "PRSA_Data_Shunyi_20130301-20170228.csv",
        "PRSA_Data_Tiantan_20130301-20170228.csv",
        "PRSA_Data_Wanliu_20130301-20170228.csv",
        "PRSA_Data_Wanshouxigong_20130301-20170228.csv",
    ]

    frames = []

    for file in files:
        table = pd.read_csv(folder + "/" + file)
        frames.append(table)

    result = pd.concat(frames, ignore_index=True)
    return result


def clean_data(raw):
    df = raw.copy()

    df = df.rename(columns={"PM2.5": "PM25"})

    df["datetime"] = pd.to_datetime(
        df[["year", "month", "day", "hour"]]
    )

    df = df.drop_duplicates(subset=["station", "datetime"])

    df["weekday"] = df["datetime"].dt.day_of_week
    df["day_type"] = np.where(
        df["weekday"] >= 5,
        "weekend",
        "weekday",
    )

    for col in ["PM25", "PM10", "SO2", "NO2", "CO", "O3"]:
        df.loc[df[col] < 0, col] = np.nan

    return df
