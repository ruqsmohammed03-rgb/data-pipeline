# Data Pipeline: CSV Cleaning and SQLite Loading

A small portfolio example that cleans a user-provided CSV and loads the cleaned data into SQLite.

**Author:** Ruqia Rasheed

> **Why I built this:** AI systems are only as good as the data fed into them. This project shows I understand how data moves from raw source to usable form — a critical skill for any AI engineer.

---

## What Is Implemented

```
data/raw/dataset.csv
      ↓  src/clean.py
data/cleaned/dataset_clean.csv
      ↓  src/load_db.py
data/database.db (table: main_data)
```

Collection, SQL analysis, visualization, and notebooks are not included in this repository.

---

## 🗂️ Project Structure

```
data-pipeline/
├── README.md
├── requirements.txt
├── src/
│   ├── clean.py
│   └── load_db.py
└── data/              ← input and generated files are not tracked
```

---

## 🏃 How to Run

```bash
# 1. Clone and install
git clone https://github.com/ruqsmohammed03-rgb/data-pipeline.git
cd data-pipeline
pip install -r requirements.txt

# 2. Place your source CSV at data/raw/dataset.csv
mkdir -p data/raw
# Copy your CSV to data/raw/dataset.csv

# 3. Clean and load it (run from the repository root)
python src/clean.py
python src/load_db.py
```

---

The cleaning script fills numeric missing values with column medians, fills text missing values with `Unknown`, removes exact duplicate rows, and parses columns whose names contain `date`. Dataset-specific keys or targets are not automatically dropped; add and validate those rules for your input.

---

## 🔗 How This Connects to AI Engineering

This pipeline is the foundation of any ML workflow:
- **clean.py** = data preprocessing (critical for model quality)
- **load_db.py** = structured storage (how production ML systems store features)
