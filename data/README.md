# data/

- `spot_production_mapping.csv` — the 30 scenic spots: destination, location,
  associated film/TV production (Appendix Table S1 of the manuscript).
- `platform_collection_stats.csv` — original/retained review counts and retention
  ratios per platform (Table 2 of the manuscript); the per-spot × platform
  breakdown is in Appendix Table S1(b).
- `review_metadata.csv` — anonymized metadata for each of the 5,000 reviews
  (platform, posting month, text length, number of images, number of aspects,
  implicit-aspect flag). Original text and images are not redistributed
  (platform agreements and personal-information protection).
- `image_manifest.csv` — anonymized text–image correspondence: every image is
  identified by an anonymized image_id linked to its review_id.
- `economic_analysis_data.csv` — scenic-spot average sentiment score (2024 reviews,
  5-fold OOF predictions averaged over five seeds) and 2024 tourist reception
  volume in thousands (Table 15 of the manuscript). `income_data_type` flags the
  19 spots with publicly released income records (`public_record`) and the 11
  spots whose income is estimated (`estimated`); estimated income is not used in
  the income correlation test.
