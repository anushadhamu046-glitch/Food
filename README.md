# Campus Food Choices — A Comprehensive Analysis & Dietary Strategies Case Study

A data-driven case study examining the eating habits, nutrition awareness, and
lifestyle pressures of college students, translated into practical dietary
strategies.

## Project Structure

```
campus-food-choices-case-study/
├── README.md
├── data/                  Raw survey responses + data dictionary
├── analysis/              Exploratory & aggregation scripts (Python) + findings
├── visualizations/        Chart specs, Tableau workbook guide, color palette
├── strategies/            Data-driven dietary strategy recommendations
├── docs/                  Methodology and the full case-study report
└── scripts/               Data cleaning utilities
```

## Quickstart

1. Install Python dependencies:
   ```bash
   pip install pandas matplotlib seaborn
   ```
2. Run the analysis:
   ```bash
   python analysis/exploratory_analysis.py
   python analysis/aggregations.py
   ```
3. Open `visualizations/tableau_workbook_guide.md` to rebuild the dashboards
   in Tableau Public using `data/survey_responses.csv`.

## Key Findings

- **Convenience wins:** "No time to cook" is the leading reason students eat out.
- **Budget shapes plates:** Cooking frequency correlates with both lower spend
  and higher produce intake.
- **Awareness gap:** Only ~34% of students check nutrition labels regularly.

## Dietary Strategies

See `strategies/dietary_strategies.md` for eight data-driven recommendations,
each paired with the finding that motivates it.
