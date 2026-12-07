"""Reproduce the store #13 town comparison from the CSVs in data/.

Run from the repository root:
    python scripts/analysis.py

Prints the comparison table, writes outputs/town_comparison.csv and
images/forecast_vs_network.png.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams["text.parse_math"] = False  # show "$" signs literally

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# Assumption: share of Redmond households' Bend sales that would move to a Redmond store.
CANNIBALIZATION_SHARE = 0.5

stores = pd.read_csv(DATA / "store_performance.csv")
ramp = pd.read_csv(DATA / "new_store_ramp_up.csv")
loyalty = pd.read_csv(DATA / "bend_loyalty_by_home_town.csv")
towns = pd.read_csv(DATA / "candidate_towns.csv")

# 1. Network benchmark: mature stores only (Riverside opened Aug 2025, partial year).
mature = stores[stores["Store ID"] != "S12"]
psf = mature["Net Sales per Sq Ft"]
avg_psf = mature["FY2025 Net Sales"].sum() / mature["Square Feet"].sum()

# 2. How far Real Estate's Year-1 forecasts have missed, on average.
forecast_miss = ramp["Actual vs Forecast"].mean()  # negative = actual below forecast

# 3. Sales Bend already gets from Redmond households (loyalty mix as a stand-in for sales mix).
bend = stores.set_index("Store").loc["Bend"]
redmond_share = loyalty.set_index("Home Town (from loyalty sign-up)").loc["Redmond", "% of Bend Loyalty Members"]
bend_sales_from_redmond = bend["FY2025 Net Sales"] * redmond_share

# Gross margin of each town's nearest Maven store, used as the new store's margin.
margin_by_store_id = stores.set_index("Store ID")["FY2025 Gross Margin %"]

rows = []
for _, t in towns.iterrows():
    town = t["Town"].split(",")[0]
    nearest_id = t["Nearest Maven Store"].split("(")[1].rstrip(")")
    margin = margin_by_store_id[nearest_id]
    adj_sales = t["Year-1 Sales Forecast: Base"] * (1 + forecast_miss)
    moved_sales = bend_sales_from_redmond * CANNIBALIZATION_SHARE if town == "Redmond" else 0.0
    gp_after_lease = (adj_sales - moved_sales) * margin - t["Annual Lease"]
    rows.append({
        "town": town,
        "base_forecast": t["Year-1 Sales Forecast: Base"],
        "adjusted_sales": adj_sales,
        "base_psf": t["Year-1 Sales Forecast: Base"] / t["Square Feet"],
        "adjusted_psf": adj_sales / t["Square Feet"],
        "low_psf": t["Year-1 Sales Forecast: Low"] / t["Square Feet"],
        "high_psf": t["Year-1 Sales Forecast: High"] / t["Square Feet"],
        "gross_margin": margin,
        "sales_moved_from_own_stores": moved_sales,
        "annual_lease": t["Annual Lease"],
        "lease_pct_of_sales": t["Annual Lease"] / adj_sales,
        "gp_after_lease": gp_after_lease,
        "build_out": t["Build-Out Cost (one-time)"],
        "gp_after_lease_per_build_dollar": gp_after_lease / t["Build-Out Cost (one-time)"],
    })
result = pd.DataFrame(rows)
# Newberg's effect on Woodburn is unknown (no loyalty-by-town data for Woodburn), so it is left at 0.

print(f"Mature stores: average ${avg_psf:.1f}/sq ft (range ${psf.min():.0f} to ${psf.max():.0f})")
print(f"Average Year-1 forecast miss: {forecast_miss:.1%}")
print(f"Bend sales from Redmond households: ${bend_sales_from_redmond:,.0f}")
print()
print(result.set_index("town").T.to_string(float_format=lambda v: f"{v:,.3f}"))

(ROOT / "outputs").mkdir(exist_ok=True)
result.to_csv(ROOT / "outputs" / "town_comparison.csv", index=False)

# Chart: Real Estate forecast range vs the mature-store band.
fig, ax = plt.subplots(figsize=(9, 3.8), dpi=150)
ax.axvspan(psf.min(), psf.max(), color="#E8F0EC", zorder=0, label=f"Mature stores (${psf.min():.0f} to ${psf.max():.0f})")
ax.axvline(avg_psf, color="#5F6B66", ls="--", lw=1, label=f"Mature-store average ${avg_psf:.0f}")
for i, r in result.iloc[::-1].reset_index(drop=True).iterrows():
    ax.plot([r.low_psf, r.high_psf], [i, i], color="#B9C4BE", lw=6, solid_capstyle="round", zorder=1)
    ax.scatter(r.base_psf, i, s=70, facecolor="white", edgecolor="#1F4E3D", lw=2, zorder=3)
    ax.scatter(r.adjusted_psf, i, s=70, color="#1F4E3D", zorder=3)
    ax.annotate(f"${r.adjusted_psf:.0f}", (r.adjusted_psf, i), xytext=(0, 10), textcoords="offset points", ha="center", fontsize=9, color="#1F4E3D", weight="bold")
    ax.annotate(f"base ${r.base_psf:.0f}", (r.base_psf, i), xytext=(0, -16), textcoords="offset points", ha="center", fontsize=8, color="#5F6B66")
ax.set_yticks(range(len(result)), result["town"][::-1])
ax.set_xlabel("Year-1 net sales per sq ft ($)")
ax.set_ylim(-0.7, len(result) - 0.3)
ax.set_title(f"After our average {abs(forecast_miss):.1%} forecast miss (solid dot), Newberg and Coos Bay\n"
             "fall below every mature store; Redmond's base forecast tops our best store", fontsize=10.5, loc="left")
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.legend(loc="lower right", fontsize=8, frameon=False)
fig.tight_layout()
(ROOT / "images").mkdir(exist_ok=True)
fig.savefig(ROOT / "images" / "forecast_vs_network.png")
print("\nWrote outputs/town_comparison.csv and images/forecast_vs_network.png")
