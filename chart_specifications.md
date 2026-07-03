# Chart Specifications

Each chart maps to a dashboard tile in the case study.

## 1. Why Students Eat Out — Donut
- **Type:** Donut/Pie
- **Source:** `reason_breakdown.csv`
- **Encoding:** slice = reason, size = count
- **Palette:** #065f46, #0d9488, #f59e0b, #dc2626, #6366f1

## 2. Cooking Frequency — Bar
- **Type:** Vertical bar
- **Source:** raw `cook_frequency` counts (ordered never→always)
- **Encoding:** x = frequency, y = student count
- **Color:** #059669

## 3. Fast Food by Class Year — Bar
- **Type:** Vertical bar
- **Source:** `fast_food_by_year.csv`
- **Encoding:** x = year, y = avg visits/week
- **Color:** #065f46

## 4. Nutrition Label Checking — Pie
- **Type:** Pie
- **Source:** `nutrition_breakdown.csv`
- **Palette:** #065f46, #059669, #34d399

## 5. Budget vs. Produce Intake — Scatter
- **Type:** Scatter
- **Source:** `budget_vs_produce.csv`
- **Encoding:** x = weekly budget ($), y = produce servings/day
- **Color:** #059669 (60% opacity)
