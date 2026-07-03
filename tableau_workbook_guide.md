# Tableau Workbook Guide

This guide rebuilds the case-study dashboards in Tableau Public.

## Setup
1. Download and install [Tableau Public](https://www.tableau.com/products/public).
2. Connect to **Text file** → select `data/survey_responses.csv`.
3. On the Data Source screen, set field types:
   - `year`, `gender`, `cook_frequency`, `nutrition_check`,
     `eating_out_reason` → **String (Dimension)**
   - All numeric fields → **Number (Measure)**

## Sheet 1 — Why Students Eat Out
- Drag `eating_out_reason` to **Color** and **Angle**.
- Mark type: **Pie**. Add labels.

## Sheet 2 — Cooking Frequency
- `cook_frequency` (ordered never→always) to **Columns**.
- `Number of Records` to **Rows**. Mark type: **Bar**.

## Sheet 3 — Fast Food by Class Year
- `year` to **Columns** (ordered freshman→graduate).
- `AVG(fast_food_week)` to **Rows**. Mark type: **Bar**.

## Sheet 4 — Nutrition Label Checking
- `nutrition_check` to **Color** and **Angle**. Mark type: **Pie**.

## Sheet 5 — Budget vs. Produce
- `budget_food_week` to **Columns**, `fruit_veg_day` to **Rows**.
- Mark type: **Circle**, opacity 60%.

## Dashboard
- Create a dashboard, drag all five sheets in a 2×3 grid.
- Add a title: "Campus Food Choices — A Comprehensive Analysis".
- Apply the palette from `color_palette.md`.
