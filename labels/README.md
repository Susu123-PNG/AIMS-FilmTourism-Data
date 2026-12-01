# Aspect-level sentiment labels (`aspect_labels.csv`, 8,650 rows)

- `aspect` ∈ {landscape_experience, transportation_convenience, tourism_services,
  cultural_experience, supporting_facilities, consumption_prices}
- `sentiment` ∈ {positive, neutral, negative}; distribution 42.8% / 24.6% / 32.6%
- `implicit_aspect`: yes for the 0.9% of reviews whose target aspect is implicit
- One row per (review, aspect) pair; a review may contribute multiple rows
  (35.6% single-aspect, 63.5% multi-aspect reviews)
- Annotation: 3 independent annotators; pre-adjudication Fleiss' Kappa = 0.84;
  disputed samples resolved by collective discussion
  (rules in `docs/annotation_guidelines.md`)
