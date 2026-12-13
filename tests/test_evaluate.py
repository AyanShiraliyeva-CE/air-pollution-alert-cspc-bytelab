import pandas as pd
import pytest

from src.evaluate import precision_recall_f1, evaluate


def test_metrics_match_manual_calculation():
    real = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0]
    predicted = [1, 1, 0, 1, 1, 0, 0, 0, 0, 0]
    precision, recall, f1 = precision_recall_f1(real, predicted)
    assert precision == pytest.approx(0.5)
    assert recall == pytest.approx(2 / 3)
    assert f1 == pytest.approx(4 / 7)


def test_perfect_prediction_gives_one():
    real = [True, False, True]
    precision, recall, f1 = precision_recall_f1(real, real)
    assert (precision, recall, f1) == (1.0, 1.0, 1.0)



def test_evaluate_uses_calendar_cut():
    calendar = pd.DataFrame({
        "station": ["A", "A"],
        "month": [1, 2],
        "day_type": ["weekday", "weekday"],
        "exceed_share": [0.9, 0.1],
    })

    test_df = pd.DataFrame({
        "station": ["A", "A"],
        "month": [1, 2],
        "day_type": ["weekday", "weekday"],
        "PM25": [100.0, 10.0],
    })

    result = evaluate(calendar, test_df, 75, 0.5)

    assert result["f1"] == 1.0

    