# Should Maven Hardware Open Store #13? A Site-Selection Analysis

Data-driven recommendation on whether a 12-store regional hardware chain should open a 13th store, and in which of three candidate towns. I combined the company's store performance data with public population, growth and competitor research, corrected the Real Estate team's forecasts for their track record, and turned it into a one-page board recommendation that is upfront about what the data can't show.

> **About this project:** a case study from Maven Analytics' *Claude Essentials for Business Professionals* course. Maven Hardware, its people and its internal data are fictional. Town populations, incomes and competitor locations are real public data, checked December 6, 2026.

**Read the full analysis (live document):** [Store #13 Expansion Recommendation](https://claude.ai/artifact/TQtaygc2KQhC8yzSXxFT6c) · **Board one-pager:** [PDF](deliverables/store13_board_onepager.pdf)

[![Board one-pager](images/board_onepager_preview.png)](deliverables/store13_board_onepager.pdf)

## The answer

**Don't approve store #13 yet.** Make **Coos Bay** the lead candidate, pass on Redmond, hold Newberg, and decide by end of Q1 2027 once store-level profit data is in.

| | Redmond | Newberg | Coos Bay |
| --- | --- | --- | --- |
| Year-1 sales, forecast corrected for past misses | $2.63M | $2.37M | $1.75M |
| Population 2025 / 5-year change | 38,199 / +19.6% | 26,720 / +11.4% | 16,204 / -1.9% |
| Big-box competition | Home Depot and Lowe's in town | Home Depot 8 mi | None within about 44 mi |
| Sales taken from the chain's own stores | About $0.39M from Bend | Unknown, from Woodburn | About $0 |
| Gross profit after lease per $1 of build-out | $0.21 | $0.18 | $0.22 |
| **Verdict** | **Pass** | **Hold** | **Lead candidate** |

![Forecast vs. mature-store range](images/forecast_vs_network.png)

## Key insights

- **The forecasts were the story.** All three recent store openings missed the Real Estate team's Year-1 forecast, by 8.5% to 17.5% (average 12.3%). After that correction, two of the three candidates land below every mature store in sales per square foot.
- **The "top pick" mostly moves existing sales.** 21% of the Bend store's loyalty members already live in Redmond, so a Redmond store would partly shift about $0.77M of Bend sales rather than add new ones.
- **The smallest town is the cleanest bet.** Coos Bay has the lowest forecast but no big-box rival nearby, no overlap with existing stores, and the lowest lease and build-out costs.
- **The most important finding is a data gap.** The data has no store-level payroll or operating costs, so no site's payback can be proven yet. The recommendation is to close that gap before committing $1.7M to $2.3M.

## Method

1. **Benchmark the chain.** Sales per square foot and gross margin for the 11 mature stores; the newest store is excluded as a partial year.
2. **Correct the forecasts.** Reduce each town's base forecast by the average miss of the last three openings (12.3%).
3. **Estimate cannibalization.** Use loyalty sign-up towns as a stand-in for where Bend's sales come from, and assume half of Redmond households' Bend spending would move to a Redmond store.
4. **Compare on return, not just sales.** Gross profit at the nearest store's margin, minus lease and lost sales, per dollar of build-out.
5. **Research each town.** Population and growth from Portland State University's certified estimates and the Census American Community Survey (via Data USA); competitors from Home Depot and Lowe's store locators.

[`scripts/analysis.py`](scripts/analysis.py) reproduces every number in the table and the chart from the CSVs in `data/`.

## Limitations

- No payroll or operating costs, so profit stops at "gross profit after lease."
- The forecast correction is based on only three openings.
- Loyalty sign-ups are a stand-in for sales mix; Newberg's effect on the Woodburn store couldn't be measured.
- Population figures cover city limits, not each store's real trade area.

## Skills demonstrated

- **Business framing:** turning an open-ended "should we expand?" into measurable criteria, including "don't expand yet" as a valid answer
- **Financial analysis:** forecast-error adjustment, cannibalization estimate, return on build-out
- **Research:** sourcing and citing public demographic and competitor data
- **Python:** pandas for the analysis, matplotlib for the chart, ReportLab for the PDF
- **Communication:** a one-page executive summary that states uncertainty plainly
- **AI-assisted analysis:** used Claude for research, drafting and automation, and checked every figure against the source data

## Repository

```
├── deliverables/   Board one-pager (PDF) and full analysis (Word copy)
├── data/           Source tables as CSV (open in the browser)
│   └── raw/        Original Excel workbooks
├── scripts/        analysis.py (numbers + chart), build_board_onepager.py (PDF)
├── outputs/        town_comparison.csv, produced by analysis.py
├── images/         Chart and one-pager preview
└── certificate/    Course certificate
```

To rerun: `pip install -r requirements.txt`, then `python scripts/analysis.py`.

## Data sources

- Internal (fictional): FY2025 store results and candidate-site file, provided with the case
- [Portland State University certified population estimates, Dec 2025](https://www.orcities.org/application/files/5617/6854/0777/LOC_Population_Alpha_2026.pdf) (via League of Oregon Cities)
- [Census American Community Survey via Data USA](https://datausa.io/locations/cities/oregon), 2024
- [Home Depot](https://www.homedepot.com/l/OR/Coos-Bay/ORPD8mGd) and [Lowe's](https://www.storelocators.com/store-lists/lowes/oregon) store locators, checked Dec 6, 2026

## Credentials

Completed [Claude Essentials for Business Professionals](certificate/claude_essentials_for_business_certificate.pdf) (Maven Analytics, December 2026).

<details>
<summary>Case brief</summary>

The case came as a request from a company executive: recommend whether to open store #13 and in which of three towns, show the numbers behind it (current store performance plus each town's population, growth and competition, with sources), produce a one-pager for the board, and be straight about anything uncertain, because a board member was pushing hard for expansion.

</details>
