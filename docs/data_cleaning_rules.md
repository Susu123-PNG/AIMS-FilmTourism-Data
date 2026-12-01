# Data collection and cleaning rules

## Collection
- Sources: Weibo, Xiaohongshu, Ctrip, Qunar, Mafengwo (publicly available content).
- Period: January 2023 – June 2025; ~24,000 raw text–image review samples.
- Search keywords: titles of film/TV works, scenic-spot names, and related topic hashtags.
- 30 scenic spots were selected for (i) a clear connection with film/TV works,
  (ii) availability of public text–image reviews during the study period, and
  (iii) matching tourist-reception statistics.

## Cleaning (applied uniformly across platforms)
1. Remove duplicate reviews and duplicate images.
2. Remove advertisements, promotional content, and content irrelevant to film and
   television tourism.
3. Remove URL links, HTML tags, special symbols, and corrupted text.
4. Filter out samples without images or with incomplete text.
- Result: 5,000 retained reviews; platform-level counts are in
  `data/platform_collection_stats.csv` and `data/spot_production_mapping.csv`
  (the per-spot platform breakdown is in Appendix Table S1(b) of the manuscript).

## Splitting safeguards
- Train/val/test (8:1:1) is performed on **original reviews before** aspect-level
  expansion; all aspect-level samples of one review stay in the same subset
  (`splits/review_splits.csv`).
- Cross-platform duplicated or highly similar reviews are grouped after duplicate
  removal and assigned as a group, so no near-duplicate content crosses subsets.
- Aspect expansion follows the SemEval-2014 Task 4 convention: a multi-aspect
  review is duplicated into one sample per aspect (`labels/aspect_labels.csv`).

## Privacy
Original review text and images are not redistributed, in accordance with platform
agreements and personal-information protection requirements. Only anonymized
review identifiers, metadata (`data/review_metadata.csv`), and the image
identifier correspondence (`data/image_manifest.csv`) are released.
