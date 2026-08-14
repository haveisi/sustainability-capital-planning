# Boiler Sustainability Capital Planning

This project looks at how a site sustainability team could prioritize boiler and facility improvement projects when carbon, energy, water, waste, and financial performance all matter at the same time.

I built the analysis around a hypothetical industrial boiler system using synthetic data. The purpose was to connect sustainability targets with actual capital planning decisions rather than treat emissions, water, and cost as separate topics.

## What I worked on

The project started with an annual operating baseline for:

- natural gas
- electricity
- water
- waste
- Scope 1 and Scope 2 emissions

From there, I created a set of potential improvement projects and evaluated each one using:

- CAPEX
- annual operating benefit
- NPV
- IRR
- simple payback
- CO2 reduction
- marginal abatement cost
- implementation readiness
- reliability
- target contribution

The projects were then combined into three portfolio scenarios.

### Scenario A

Focuses on lower-cost, more implementation-ready efficiency projects.

It closes most of the energy, carbon, and water gaps, but does not address waste.

### Scenario B

Adds water optimization and rooftop solar.

This scenario reaches the modeled carbon and water targets, but still leaves a natural gas reduction gap.

### Scenario C

Adds organics diversion to Scenario B.

This brings the portfolio close to the waste reduction target without automatically funding every weak business case.

## Why I used Python

The main project calculations were first developed in Excel.

I then used Python as a separate validation layer to:

- read the project analysis directly from the workbook
- check project IDs and missing values
- identify projects with negative annual benefits
- reproduce Scenario A, B, and C totals
- calculate target closure and remaining gaps
- export clean datasets for Power BI

This gave me an independent check that the scenario results were consistent with the Excel model.

## Power BI

I used Power BI to turn the analysis into a more practical management view.

The dashboard focuses on:

- portfolio CAPEX
- annual net benefit
- carbon target closure
- water target closure
- comparison of Scenario A, B, and C
- project-level investment versus carbon impact
- project prioritization and recommendations

The goal was to make the tradeoffs visible: some projects have strong economics, some are important for target closure, and some need redesign before investment.

## Dashboard

![Boiler Sustainability Capital Planning Dashboard](images/boiler_sustainability_dashboard.png)

## Tools

- Excel
- Python
- pandas
- Power BI
- basic financial modeling
- GHG accounting
- sustainability target and portfolio analysis

## Main takeaway

The exercise reinforced that sustainability capital planning is not just about selecting the project with the largest emissions reduction or the shortest payback.

A useful portfolio has to balance financial performance, environmental impact, implementation readiness, and the specific gaps that remain against site targets.

## Data note

All data used in this project are synthetic and were created for learning and portfolio demonstration purposes. They are not official UW-Stevens Point operating data.