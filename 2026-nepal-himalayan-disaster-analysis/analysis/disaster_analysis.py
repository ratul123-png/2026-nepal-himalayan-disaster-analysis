import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "visualizations"
OUT.mkdir(exist_ok=True)

cas = pd.read_csv(DATA / "casualty_snapshots.csv")
cas["date"] = pd.to_datetime(cas["date"])

nepal = cas[cas["area"] == "Nepal"].copy()
nepal = nepal.sort_values("date").drop_duplicates("date", keep="last")

plt.figure(figsize=(9,5))
plt.plot(nepal["date"], nepal["confirmed_deaths"], marker="o")
plt.title("Reported Confirmed Deaths in Nepal — Snapshot Timeline")
plt.xlabel("Date")
plt.ylabel("Confirmed deaths")
plt.grid(True, alpha=0.25)
plt.tight_layout()
plt.savefig(OUT / "reported_deaths_timeline.png", dpi=180)
plt.close()

plt.figure(figsize=(9,5))
plt.plot(nepal["date"], nepal["missing"], marker="o")
plt.title("Reported Missing Persons in Nepal — Snapshot Timeline")
plt.xlabel("Date")
plt.ylabel("People reported missing")
plt.grid(True, alpha=0.25)
plt.tight_layout()
plt.savefig(OUT / "missing_timeline.png", dpi=180)
plt.close()

print("Analysis complete. Charts saved to:", OUT)
print("\nLatest Nepal snapshot:")
print(nepal.tail(1).to_string(index=False))
