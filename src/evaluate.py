import numpy as np

from src.risk import add_exceedance, DAILY_KEYS


def precision_recall_f1(real, predicted):
    real = np.asarray(real, dtype=bool)
    predicted = np.asarray(predicted, dtype=bool)

    tp = (real & predicted).sum()
    fp = (~real & predicted).sum()
    fn = (real & ~predicted).sum()

    precision = tp / (tp + fp) if tp + fp > 0 else 0.0
    recall = tp / (tp + fn) if tp + fn > 0 else 0.0

    if precision + recall > 0:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = 0.0

    return precision, recall, f1


def evaluate(calendar, test_df, threshold, cut, keys=DAILY_KEYS):
    d = add_exceedance(test_df, threshold)

    merged = d.merge(calendar, on=list(keys), how="left")
    merged = merged.dropna(subset=["exceed_share"])

    predicted = merged["exceed_share"] >= cut
    real = merged["exceed"]

    precision, recall, f1 = precision_recall_f1(real, predicted)

    base_rate = float(real.mean())
    lift = precision / base_rate if base_rate > 0 else 0.0

    return {
        "cut": cut,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "base_rate": base_rate,
        "lift": lift,
    }


def baseline_all_dangerous(test_df, threshold):
    d = add_exceedance(test_df, threshold)

    real = d["exceed"]
    predicted = np.ones(len(d), dtype=bool)

    precision, recall, f1 = precision_recall_f1(real, predicted)

    return {
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
