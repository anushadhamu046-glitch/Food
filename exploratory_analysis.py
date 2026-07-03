"""Exploratory data analysis on the campus food-choices survey."""
import pandas as pd

df = pd.read_csv("../data/survey_responses.csv")

print("=== Overview ===")
print(df.describe(include="all").T)

print("\n=== Eating-out reasons ===")
print(df["eating_out_reason"].value_counts(normalize=True).round(3))

print("\n=== Cooking frequency ===")
print(df["cook_frequency"].value_counts())

print("\n=== Nutrition label checking ===")
print(df["nutrition_check"].value_counts(normalize=True).round(3))

# Does cooking more mean more produce?
produce_by_cook = df.groupby("cook_frequency")["fruit_veg_day"].mean().round(2)
print("\n=== Avg produce servings by cooking frequency ===")
print(produce_by_cook)

# Fast food by class year
ff_by_year = df.groupby("year")["fast_food_week"].mean().round(2)
print("\n=== Avg fast-food visits by class year ===")
print(ff_by_year)
