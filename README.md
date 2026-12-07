# Maven Hardware: Store #13 Expansion Recommendation

Data-driven recommendation on whether Maven Hardware should open store #13 and where. Compares 12-store performance with researched population, growth and competition for Redmond, Newberg and Coos Bay, adjusts for past forecast misses, and produces a sourced board one-pager that flags open questions and data gaps.

**Full analysis (live document): [Store #13 Expansion Recommendation](https://claude.ai/artifact/TQtaygc2KQhC8yzSXxFT6c)**

## Recommendation

**Do not approve store #13 at the December 14, 2026 board meeting.** Make **Coos Bay** the lead candidate, pass on Redmond, hold Newberg, and bring a go or no-go decision back by end of Q1 2027, once store-level profit data and Riverside's 18-month results are in.

| | Redmond | Newberg | Coos Bay |
| --- | --- | --- | --- |
| Year-1 sales (forecast less 12.3%) | $2.63M | $2.37M | $1.75M |
| Population 2025 / 5-year change | 38,199 / +19.6% | 26,720 / +11.4% | 16,204 / -1.9% |
| Big-box competition | Home Depot and Lowe's in town | Home Depot 8 mi | None within about 44 mi |
| Sales taken from our own stores | About $0.39M from Bend | Unknown, from Woodburn | About $0 |
| Gross profit after lease per $1 of build-out | $0.21 | $0.18 | $0.22 |
| Verdict | Pass | Hold | Lead candidate |

**Why not now:** all three recent openings missed the Real Estate team's Year-1 forecast (by 8.5% to 17.5%, average 12.3%), the newest store is still at $61 per sq ft against $84 for mature stores, and the data has no store-level payroll or operating costs, so no site's payback can be shown yet.

## What's in this repository

| File | What it is |
| --- | --- |
| `Expansion Recommendation.pdf` | One-page board summary |
| [Store #13 Expansion Recommendation](https://claude.ai/artifact/TQtaygc2KQhC8yzSXxFT6c) | Full analysis, live in Claude: store performance, town research, comparison, data gaps, sources (Word copy: `Store #13 Expansion Recommendation.docx`) |
| `store_performance.xlsx` | FY2025 results for the 12 stores (input, Excel download) |
| `candidate_towns.xlsx` | Real Estate site data and forecasts for the 3 towns (input, Excel download) |

GitHub can't preview Excel files, so each sheet is also saved as a CSV that opens as a table in the browser:

| Viewable table | From |
| --- | --- |
| [Store performance](data/store_performance.csv) | `store_performance.xlsx` |
| [Bend loyalty by home town](data/bend_loyalty_by_home_town.csv) | `store_performance.xlsx` |
| [New store ramp-up](data/new_store_ramp_up.csv) | `store_performance.xlsx` |
| [Candidate towns](data/candidate_towns.csv) | `candidate_towns.xlsx` |

## Sources

Portland State University certified population estimates (Dec 2025, via League of Oregon Cities), Census ACS via Data USA (2024), and Home Depot and Lowe's store locators (checked Dec 6, 2026). Full links are in the analysis document.

## Original brief

Hi - We haven't officially met, but Han and Luke won't stop talking about what you've been doing with AI.

I need help with a big one. We're considering opening store #13, and I'm presenting a recommendation to the board next month. One of our board members, Mr. Palpatine, has been pushing very hard for expansion. I'd like the numbers to make this decision, not him.

Could you put together:

A recommendation on whether we should expand, and which of our 3 candidate towns makes the most sense
The numbers behind it: how our current stores perform, plus what you can find on each town (population, growth, nearby competition), with sources
A clean one-pager I can hand to the board

Build it in our Maven Hardware Project so my team can keep working on it after you're done. And between now and the board meeting, send me a short update every Monday with anything new on the three towns: competitor openings, local news, anything that changes the picture.

One more thing: be straight with me about what you're unsure of. I'd rather hear it from you than from Palpatine.
