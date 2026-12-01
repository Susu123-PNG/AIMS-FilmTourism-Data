"""Scenic-spot sentiment-score aggregation (Section 4.3.4 of the manuscript).

Input: aspect-level predicted probabilities with out-of-fold fold information.
  CSV columns: review_id, spot_id, aspect, p_positive, p_neutral, p_negative, oof_fold
Rule:
  s_ra        = p_positive + 0.5 * p_neutral            (aspect-level score)
  review      = mean over aspects of the same review      (equal weight per aspect)
  spot score  = mean over reviews of the spot
Only rows whose oof_fold was held out during the training of the predicting model
may be used, so no scored review enters the training of its own predictor.
"""
import pandas as pd

def aggregate_scores(prob_csv):
    df = pd.read_csv(prob_csv)
    df["s_ra"] = df["p_positive"] + 0.5 * df["p_neutral"]
    review = df.groupby(["spot_id", "review_id"], as_index=False)["s_ra"].mean()
    spot = review.groupby("spot_id", as_index=False)["s_ra"].mean()
    spot = spot.rename(columns={"s_ra": "sentiment_score"})
    return spot.sort_values("spot_id").reset_index(drop=True)

if __name__ == "__main__":
    import sys
    out = aggregate_scores(sys.argv[1])
    out.to_csv(sys.argv[2], index=False)
    print(out)
