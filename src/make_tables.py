from pathlib import Path

import pandas as pd

from src.settings import (
    THRESHOLD,
    SPLIT_YEAR,
    VAL_YEAR,
    VARIANTS,
    ABLATION,
    CUT,
    QUANTILES,
)
from src.analysis import check_normality, compare_day_types
from src.data_utils import clean_data, load_all_stations
from src.evaluate import baseline_all_dangerous, evaluate
from src.risk import build_risk_calendar, split_by_time, prepare_daily_data


def main(raw_dir, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    df = clean_data(load_all_stations(raw_dir))

    stats = compare_day_types(df)
    stats.update(
        {"norm_" + k: v for k, v in check_normality(df).items()}
    )
    pd.DataFrame([stats]).to_csv(out / "stats.csv", index=False)

    
    train_all_raw, test_raw = split_by_time(df, SPLIT_YEAR)
    train_raw, val_raw = split_by_time(train_all_raw, VAL_YEAR)

    
    train_all = prepare_daily_data(train_all_raw)
    train = prepare_daily_data(train_raw)
    val = prepare_daily_data(val_raw)
    test = prepare_daily_data(test_raw)

    
    rows = [
        {
            "variant": "all days dangerous",
            **baseline_all_dangerous(val, THRESHOLD),
        }
    ]

    for name, keys in ABLATION.items():
        calendar = build_risk_calendar(train, THRESHOLD, keys)

        for q in QUANTILES:
            cut = float(calendar["exceed_share"].quantile(q))

            result = evaluate(
                calendar, val, THRESHOLD, cut, keys
            )

            rows.append(
                {
                    "variant": name,
                    "quantile": q,
                    **result,
                }
            )

    pd.DataFrame(rows).to_csv(
        out / "validation_variants.csv", index=False
    )

    
    rows = [
        {
            "rule": "all days dangerous",
            **baseline_all_dangerous(test, THRESHOLD),
        }
    ]

    for name, keys in VARIANTS.items():
        calendar = build_risk_calendar(train_all, THRESHOLD, keys)

        result = evaluate(
            calendar, test, THRESHOLD, CUT, keys
        )

        rows.append({"rule": name, **result})

        calendar.to_csv(
            out / f"calendar_{name}.csv", index=False
        )

    pd.DataFrame(rows).to_csv(
        out / "evaluation.csv", index=False
    )


if __name__ == "__main__":
    main("data/raw", "results/tables")
