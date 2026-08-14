import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


# 1. Define project folder and workbook path
project_root = Path(__file__).resolve().parent

data_path = (
    project_root
    / "Data"
    / "UWSP_Boiler_Primary_Practice_Workbook.xlsx"
)

print("Workbook path:", data_path)
print("File exists:", data_path.exists())


# 2. Inspect workbook sheets
xls = pd.ExcelFile(data_path)

print("\nWorkbook sheets:")
print(xls.sheet_names)


# 3. Read Project_Analysis using the correct header row
projects = pd.read_excel(
    data_path,
    sheet_name="Project_Analysis",
    header=2
)

# 4. Clean column names
projects.columns = projects.columns.astype(str).str.strip()


# 5. Inspect the data
print("\nFirst rows:")
print(projects.head())

print("\nColumns:")
print(projects.columns.tolist())


# 6. Keep only the fields needed for portfolio analysis
portfolio = projects[
    [
        "Project ID",
        "Project",
        "CAPEX ($)",
        "Annual Net Benefit ($/yr)",
        "CO2e Reduction (t/yr)",
        "Gas Saved (MMBtu/yr)",
        "Electricity Saved (kWh/yr)",
        "Water Saved (gal/yr)",
        "Landfill Avoided (ton/yr)",
        "NPV ($)",
        "IRR (%)",
        "Simple Payback (yr)",
        "MAC ($/tCO2e)2",
        "Priority Score",
        "Rank",
        "Recommendation"
    ]
].copy()

print("\nPortfolio table:")
print(portfolio)

print("\nProjects with negative annual net benefit:")
print(
    portfolio.loc[
        portfolio["Annual Net Benefit ($/yr)"] < 0,
        ["Project ID", "Project", "Annual Net Benefit ($/yr)"]
    ]
)


# 8. Define portfolio scenarios
scenarios = {
    "Scenario A": ["P01", "P02", "P03", "P04", "P10"],

    "Scenario B": [
        "P01", "P02", "P03", "P04", "P10",
        "P06", "P09"
    ],

    "Scenario C": [
        "P01", "P02", "P03", "P04", "P10",
        "P06", "P09", "P07"
    ]
}

# 9. Required reductions
targets = {
    "CO2e Reduction (t/yr)": 3296.71,
    "Gas Saved (MMBtu/yr)": 46518.7,
    "Electricity Saved (kWh/yr)": 852292.6,
    "Water Saved (gal/yr)": 5598833,
    "Landfill Avoided (ton/yr)": 125.65
}

# 10. Aggregate each scenario
scenario_results = []

for scenario_name, project_ids in scenarios.items():

    selected = portfolio[
        portfolio["Project ID"].isin(project_ids)
    ]

    scenario_results.append(
        {
            "Scenario": scenario_name,
            "CAPEX ($)": selected["CAPEX ($)"].sum(),
            "Annual Net Benefit ($/yr)": selected["Annual Net Benefit ($/yr)"].sum(),
            "CO2e Reduction (t/yr)": selected["CO2e Reduction (t/yr)"].sum(),
            "Gas Saved (MMBtu/yr)": selected["Gas Saved (MMBtu/yr)"].sum(),
            "Electricity Saved (kWh/yr)": selected["Electricity Saved (kWh/yr)"].sum(),
            "Water Saved (gal/yr)": selected["Water Saved (gal/yr)"].sum(),
            "Landfill Avoided (ton/yr)": selected["Landfill Avoided (ton/yr)"].sum()
        }
    )

scenario_df = pd.DataFrame(scenario_results)

print("\nScenario totals:")
print(scenario_df.round(2))

# 11. Calculate target closure percentages
scenario_df["Carbon Closure %"] = (
    scenario_df["CO2e Reduction (t/yr)"]
    / targets["CO2e Reduction (t/yr)"]
    * 100
)

scenario_df["Gas Closure %"] = (
    scenario_df["Gas Saved (MMBtu/yr)"]
    / targets["Gas Saved (MMBtu/yr)"]
    * 100
)

scenario_df["Electricity Closure %"] = (
    scenario_df["Electricity Saved (kWh/yr)"]
    / targets["Electricity Saved (kWh/yr)"]
    * 100
)

scenario_df["Water Closure %"] = (
    scenario_df["Water Saved (gal/yr)"]
    / targets["Water Saved (gal/yr)"]
    * 100
)

scenario_df["Waste Closure %"] = (
    scenario_df["Landfill Avoided (ton/yr)"]
    / targets["Landfill Avoided (ton/yr)"]
    * 100
)

# 12. Calculate remaining gaps
scenario_df["CO2 Remaining Gap"] = (
    targets["CO2e Reduction (t/yr)"]
    - scenario_df["CO2e Reduction (t/yr)"]
).clip(lower=0)

scenario_df["Gas Remaining Gap"] = (
    targets["Gas Saved (MMBtu/yr)"]
    - scenario_df["Gas Saved (MMBtu/yr)"]
).clip(lower=0)

scenario_df["Electricity Remaining Gap"] = (
    targets["Electricity Saved (kWh/yr)"]
    - scenario_df["Electricity Saved (kWh/yr)"]
).clip(lower=0)

scenario_df["Water Remaining Gap"] = (
    targets["Water Saved (gal/yr)"]
    - scenario_df["Water Saved (gal/yr)"]
).clip(lower=0)

scenario_df["Waste Remaining Gap"] = (
    targets["Landfill Avoided (ton/yr)"]
    - scenario_df["Landfill Avoided (ton/yr)"]
).clip(lower=0)

print("\nScenario closure summary:")

print(
    scenario_df[
        [
            "Scenario",
            "Carbon Closure %",
            "Gas Closure %",
            "Electricity Closure %",
            "Water Closure %",
            "Waste Closure %"
        ]
    ].round(1)
)


# 13. Simple QA reconciliation
expected_a_capex = 1490000
expected_a_co2 = 2448.95

actual_a = scenario_df.loc[
    scenario_df["Scenario"] == "Scenario A"
].iloc[0]

print("\nQA checks:")
print(
    "Scenario A CAPEX:",
    "PASS" if np.isclose(actual_a["CAPEX ($)"], expected_a_capex) else "CHECK"
)

print(
    "Scenario A CO2:",
    "PASS" if np.isclose(actual_a["CO2e Reduction (t/yr)"], expected_a_co2, rtol=0.001) else "CHECK"
)

# 14. Export clean outputs for Power BI
output_dir = project_root / "outputs"
output_dir.mkdir(exist_ok=True)

portfolio.to_csv(
    output_dir / "project_results.csv",
    index=False
)

scenario_df.to_csv(
    output_dir / "scenario_results.csv",
    index=False
)

print("\nFiles exported to:", output_dir)