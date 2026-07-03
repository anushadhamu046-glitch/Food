# Methodology

## Survey Design
A 14-question mixed-methods survey distributed to undergraduate and graduate
students. Questions cover demographics, cooking behavior, nutrition awareness,
budget, and lifestyle factors.

## Sampling
125 respondents across all class years (freshman–graduate) and gender groups.
Responses were self-reported.

## Variables
See `data/data_dictionary.md` for the full field list and coding.

## Analysis Pipeline
1. Clean raw responses (`scripts/data_cleaning.py`).
2. Run exploratory analysis (`analysis/exploratory_analysis.py`).
3. Compute dashboard aggregations (`analysis/aggregations.py`).
4. Visualize per `visualizations/chart_specifications.md`.
5. Derive strategies in `strategies/dietary_strategies.md`.

## Limitations
- Self-reported data is subject to social-desirability and recall bias.
- Sample skews toward a single campus population.
- "Diet health" is a subjective self-rating, not a clinical measure.
