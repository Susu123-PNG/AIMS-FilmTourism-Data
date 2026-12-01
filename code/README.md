# Code

## Contents
| File | Description |
|---|---|
| `config_aims.yaml` | AIMS training configuration (image size, batch size, learning rate, attention heads, dropout, optimizer, loss, early stopping, encoder-depth selection, seeds) — Table 6 of the manuscript |
| `sentiment_score_aggregation.py` | Scenic-spot sentiment-score aggregation from out-of-fold aspect-level probabilities (Section 4.3.4) |
| `economic_regression.py` | OLS with HC3 robust standard errors and leave-one-scenic-spot-out cross-validation (Section 4.3.4) |

## Environment
Python 3.9+, `numpy`, `pandas`, `scipy`. Model training additionally uses `torch`,
`transformers`, and `torchvision` (BERT-base ×2, ResNet-152, CLIP ViT-B/32).

## Execution
```bash
# aggregate out-of-fold aspect probabilities into scenic-spot sentiment scores
python sentiment_score_aggregation.py aspect_probabilities_oof.csv sentiment_scores.csv

# main economic regression + leave-one-scenic-spot-out prediction
python economic_regression.py ../data/economic_analysis_data.csv
```

## Reproducibility notes
- Five fixed random seeds (`config_aims.yaml`); identical review-level splits and
  label definitions for all models (`splits/review_splits.csv`).
- Early stopping: validation accuracy and macro-F1 unchanged for 10 consecutive
  epochs; encoder depth selected by validation macro-F1 (4 layers chosen from
  0/1/2/3/4/6); the test set is never used for selection.
