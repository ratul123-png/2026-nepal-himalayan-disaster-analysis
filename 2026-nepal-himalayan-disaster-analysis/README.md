# When the Himalayas Move: 2026 Nepal–Tibet Disaster Analysis

A scholarship-ready, data-driven research project documenting the catastrophic flash-flood/debris-flow disaster that began on **26 August 2026** in the Nepal–Tibet border region.

> **Data status:** This repository is a living research project. Casualty and missing-person figures changed rapidly during the first days of the disaster. The snapshot in this repository is dated **29 August 2026** and is explicitly labelled by source/date rather than presented as a final toll.

## Research question

How did a high-altitude ice/rock collapse and cascading river processes produce a catastrophic flood, and what can data, remote sensing, AI and resilient infrastructure do to reduce future Himalayan disaster risk?

## Key findings

- The event began in the **Lhende Khola–Bhote Koshi–Trishuli river system**.
- Scientific reporting points to an **ice/rock avalanche or glacier-related collapse** followed by cascading debris and water movement.
- The event was initially confused with an earthquake because the collapse generated seismic signals; later reporting attributed the signal to the landslide itself.
- Water levels in the Trishuli reportedly rose by as much as **9 metres in 30 minutes**.
- Infrastructure including roads, bridges and hydropower facilities was heavily damaged.
- A secondary hazard emerged when debris blocked drainage and created temporary water bodies.
- Climate change should be treated as a **risk multiplier/hypothesis requiring attribution**, not as the proven single cause of this specific collapse.

## 29 August 2026 snapshot

According to reporting published on 29 August:
- Nepal's disaster agency reported **626 deaths** and **2,426 missing** in Nepal.
- China separately reported **7 deaths** and **554 missing** in Tibet.
- More than **3,700 people had been rescued in Nepal** according to AP reporting.
- Nepal's finance minister estimated reconstruction costs at approximately **US$4–5 billion**.
- Reuters reported that more than **12% of Nepal's national power generation** was impacted.

Because these numbers can change, always cite the source/date when using them.

## Repository structure

```text
2026-nepal-himalayan-disaster-analysis/
├── README.md
├── LICENSE
├── data/
│   ├── event_timeline.csv
│   └── casualty_snapshots.csv
├── analysis/
│   └── disaster_analysis.py
├── docs/
│   ├── documentary_script.md
│   └── research_summary.md
├── references/
│   └── sources.md
├── visualizations/
│   └── README.md
└── dashboard/
    └── README.md
```

## How to run the analysis

Requires Python 3.10+.

```bash
pip install pandas matplotlib
python analysis/disaster_analysis.py
```

Charts will be generated in `visualizations/`.

## Important methodology note

This project intentionally separates:
1. **Observed/reported facts**
2. **Expert interpretation**
3. **Scientific hypotheses**
4. **Unresolved questions**

Do not present an unverified causal claim as fact. In particular, the repository does **not** claim that climate change alone caused the disaster.

## Suggested scholarship framing

This project demonstrates:
- independent research
- data literacy
- Python analysis
- scientific source evaluation
- environmental awareness
- disaster-risk thinking
- technology-for-social-impact thinking

## Author

**Md Ratul**  
Independent student research project  
Bangladesh
