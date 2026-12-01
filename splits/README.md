# Review splits (`review_splits.csv`, 5,000 rows)

| column | description |
|---|---|
| review_id | anonymized original-review identifier (stable across all files) |
| spot_id | Spot 1–30, mapped to names in `data/spot_production_mapping.csv` |
| subset | train (4,000) / val (500) / test (500), 8:1:1 per original review, split **before** aspect expansion; all aspect-level samples of one review stay in the same subset |
| oof_fold | out-of-fold fold id 0–4 used to generate scenic-spot sentiment scores; each review is predicted only by models trained on the other four folds |

Cross-platform duplicated or near-duplicate reviews were grouped before splitting,
so no near-duplicate content crosses subsets. All models use this same split file.
