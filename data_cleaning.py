"""Clean raw survey responses into analysis-ready CSV."""
import pandas as pd

raw = pd.read_csv("../data/survey_responses.csv")

# Normalize enum casing
for col in ["gender", "year", "cook_frequency", "nutrition_check", "eating_out_reason"]:
    raw[col] = raw[col].str.strip().str.lower()

# Clamp numeric ranges
raw["gpa"] = raw["gpa"].clip(0, 4)
raw["fruit_veg_day"] = raw["fruit_veg_day"].clip(lower=0)
raw["fast_food_week"] = raw["fast_food_week"].clip(lower=0)
raw["budget_food_week"] = raw["budget_food_week"].clip(lower=0)

# Order categoricals
raw["cook_frequency"] = pd.Categorical(
    raw["cook_frequency"],
    categories=["never", "rarely", "sometimes", "often", "always"],
    ordered=True,
)
raw["year"] = pd.Categorical(
    raw["year"],
    categories=["freshman", "sophomore", "junior", "senior", "graduate"],
    ordered=True,
)

raw.to_csv("survey_responses_clean.csv", index=False)
print(f"Cleaned {len(raw)} rows -> survey_responses_clean.csv")
