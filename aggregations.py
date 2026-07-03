"""Compute and export the aggregations used by the dashboards."""
import pandas as pd

df = pd.read_csv("../data/survey_responses.csv")

# Reason breakdown
reason = df["eating_out_reason"].value_counts().rename_axis("reason").reset_index(name="count")
reason.to_csv("reason_breakdown.csv", index=False)

# Average fast food by year
year_order = ["freshman", "sophomore", "junior", "senior", "graduate"]
ff = df.groupby("year")["fast_food_week"].mean().reindex(year_order).round(2)
ff.rename("avg_fast_food").to_csv("fast_food_by_year.csv")

# Nutrition checking
nut = df["nutrition_check"].value_counts().rename_axis("nutrition_check").reset_index(name="count")
nut.to_csv("nutrition_breakdown.csv", index=False)

# Budget vs produce (scatter source)
df[["budget_food_week", "fruit_veg_day"]].to_csv("budget_vs_produce.csv", index=False)

print("Aggregations written: reason_breakdown.csv, fast_food_by_year.csv,")
print("nutrition_breakdown.csv, budget_vs_produce.csv")
