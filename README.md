# Supplementary materials — AIMS: Aspect-guided Multi-layer Interactive Multimodal Sentiment Analysis

**Version:** v1.0 (corresponding to the revised manuscript)
**Paper:** Aspect-guided Multi-layer Interactive Multimodal Sentiment Analysis and Its
Association with Film and Television Tourism Market Performance
**Contact:** Haifeng Jin (jhf800@126.com)

## Scope
Supporting materials for verification and reproduction of the reported results.
Original review text and images are **not** included, because their public release is
restricted by platform agreements and personal-information protection requirements.
All released data are anonymized: stable review identifiers, labels, metadata,
and consolidated results.

## Directory structure
```
├── README.md
├── data/
│   ├── spot_production_mapping.csv   # 30 spots: names, locations, film/TV works (Table S1)
│   ├── platform_collection_stats.csv # platform-level collection and retention (Table 2)
│   ├── review_metadata.csv           # anonymized per-review metadata (5,000 rows)
│   ├── image_manifest.csv            # anonymized text–image correspondence
│   └── economic_analysis_data.csv    # spot-level sentiment scores & 2024 tourist volumes (Table 15)
├── docs/
│   ├── annotation_guidelines.md      # aspect definitions, special cases, agreement procedure
│   ├── data_cleaning_rules.md        # collection, cleaning, and splitting rules
│   └── control_variable_definitions.md
├── labels/
│   └── aspect_labels.csv             # 8,650 aspect-level labels (anonymized review IDs)
├── splits/
│   └── review_splits.csv             # train/val/test subsets and OOF folds (5,000 reviews)
├── code/
│   ├── config_aims.yaml              # training configuration (Table 6)
│   ├── sentiment_score_aggregation.py
│   ├── economic_regression.py
│   └── README.md
└── results/                          # consolidated classification & economic results (CSV)
```

## How to reproduce
1. Check the dataset construction rules in `docs/`.
2. Join `splits/review_splits.csv` with `labels/aspect_labels.csv` on `review_id`
   to reconstruct the exact train/val/test and out-of-fold partitions described in
   Sections 4.1 and 4.3.4 of the manuscript.
3. Run the economic analysis directly:
   ```bash
   python code/economic_regression.py data/economic_analysis_data.csv
   ```
4. Compare the outputs with the reference results in `results/`.

## Notes
- Spot IDs (Spot 1–30) are used consistently across all files; actual scenic-spot
  names are given in `data/spot_production_mapping.csv`.
- Tourism income is a supplementary indicator only; see `data/README.md` for the
  public-record vs. estimated flags.
