from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

working_folder = Path(__file__).parent / "data" / "working"
scenarios = pd.read_csv(working_folder / "july_budget_scenarios.csv")

one_day = scenarios[scenarios["lead_time_days"] == 1]

print(one_day[["daily_budget", "policy", "weighted_shortage"]].to_string(index=False))
fig, ax = plt.subplots()

for policy, rows in one_day.groupby("policy"):
    rows = rows.sort_values("daily_budget")
    ax.plot(rows["daily_budget"], rows["weighted_shortage"], marker="o", label=policy)

ax.set_title("July: weighted shortage by budget")
ax.set_xlabel("Daily purchasing budget")
ax.set_ylabel("Weighted shortage (points)")
ax.legend(title="Policy")

fig.tight_layout()
chart_path = working_folder / "july_weighted_shortage.png"
fig.savefig(chart_path, dpi=150)
print(f"Chart saved to: {chart_path}")

plt.show()
