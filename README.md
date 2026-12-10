# Data Pipeline: End-to-End with Python & SQL

A reproducible portfolio pipeline that collects or generates raw data, cleans it, loads SQLite tables, runs SQL analysis, and exports charts.

**Author:** Ruqia Rasheed

> **Why I built this:** AI systems are only as good as the data fed into them. This project shows I understand how data moves from raw source to usable form — a critical skill for any AI engineer.

---

## What the Pipeline Does

```
[Raw Data Source]
      ↓  collect.py
[Raw CSV]
      ↓  clean.py
[Cleaned CSV] ──→ [SQLite Database]
      ↓  queries/
[SQL Analysis]
      ↓  visualize.py
[Charts + Report]
```

Each step is a separate, testable script — not one giant notebook.

---

## 🗂️ Project Structure

```
data-pipeline/
├── README.md
├── LEARNING.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── raw/           ← original data, never modified
│   └── cleaned/       ← output of clean.py
│
├── notebooks/
│   └── exploration.ipynb   ← scratchpad for experiments
│
├── queries/
│   ├── summary_stats.sql
│   ├── top_performers.sql
│   └── trends_over_time.sql
│
├── src/
│   ├── collect.py     ← download or generate raw data
│   ├── clean.py       ← pandas cleaning logic
│   ├── load_db.py     ← load cleaned CSV into SQLite
│   └── visualize.py   ← generate charts from DB
│
└── outputs/
    └── charts/        ← generated visualizations
```

---

## 🏃 How to Run

```bash
# 1. Clone and install
git clone https://github.com/ruqsmohammed03-rgb/data-pipeline.git
cd data-pipeline
pip install -r requirements.txt

# 2. Run the pipeline end-to-end
python src/collect.py      # fetch/generate raw data
python src/clean.py        # clean + save to data/cleaned/
python src/load_db.py      # load into SQLite
python src/visualize.py    # generate charts to outputs/charts/

# 3. Or explore interactively
jupyter notebook notebooks/exploration.ipynb
```

---

## 📦 Requirements

```
pandas
numpy
matplotlib
seaborn
jupyter
requests        # for data collection
```

---

## 🔗 How This Connects to AI Engineering

This pipeline is the foundation of any ML workflow:
- **collect.py** = data ingestion (feeds into training datasets)
- **clean.py** = data preprocessing (critical for model quality)
- **load_db.py** = structured storage (how production ML systems store features)
- **queries/** = feature exploration (understanding what goes into the model)
- **visualize.py** = monitoring & reporting (how you track model data drift)
