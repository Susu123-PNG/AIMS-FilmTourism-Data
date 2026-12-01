# Control variable definitions (tourism-market analysis, year 2024)

The main regression explains 2024 tourist reception volume with the scenic-spot
average sentiment score and seven controls:

| Variable | Definition |
|---|---|
| average_sentiment_score | Mean over reviews and aspects of (p_positive + 0.5 × p_neutral) from 5-fold out-of-fold predictions, averaged over five random seeds |
| film_tv_attention | Annual online-attention indicator of the associated film/TV work |
| publicity_intensity | Number of officially recorded promotional activities |
| reception_capacity | Scale of reception facilities of the scenic spot |
| transportation_accessibility | Travel time from major transportation hubs to the scenic spot |
| regional_economic_level | Per-capita regional GDP of the scenic spot's location |
| ticket_price | Standard ticket price of the scenic spot |
| major_event_policy | Indicator variable based on officially recorded major events / policy support in the year |

Processing: continuous variables are standardized before entering the regression;
inference uses HC3 heteroskedasticity-robust standard errors. Robustness checks
include clustering by film/TV production, clustering by city, production fixed
effects, and a parsimonious specification (sentiment score + film_tv_attention +
reception_capacity + transportation_accessibility).

Notes:
- A seasonality variable (peak-season tourists / annual total tourists) was
  excluded from the main specification because it is constructed from the outcome.
- Tourism income: 19 of 30 spots have publicly released income records (flagged
  `public_record` in `data/economic_analysis_data.csv`); the income of the other
  11 spots is estimated from tourist volume and regional consumption levels
  (flagged `estimated`) and is used only as a supplementary indicator.
