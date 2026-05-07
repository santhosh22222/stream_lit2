# Graph Gallery — Streamlit

An interactive Streamlit dashboard that visualizes two datasets using 8 different chart types, powered by Plotly.

# screenshots
<img width="1870" height="920" alt="image" src="https://github.com/user-attachments/assets/55f7a280-a505-41bd-ab5c-ad675ce60abe" />
<img width="1879" height="905" alt="image" src="https://github.com/user-attachments/assets/0ef08ca1-1c63-47fd-a31f-96455cf73dd3" />


## Datasets

| Dataset | Description |
|---|---|
| **Monthly Sales** | Revenue of Product A vs Product B across 12 months |
| **Student Scores** | Math & Science scores of 100 students grouped by Grade (A–D) |

## Chart Types

- Line
- Bar
- Area
- Scatter
- Histogram
- Box
- Pie
- Heatmap

## Features

- Switch datasets and chart types from the **sidebar**
- Hover over charts to see exact values
- Expand **"View raw data"** to inspect the underlying numbers
- Summary statistics shown at the bottom

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
streamlit run graphs.py
```

App opens at **http://localhost:8501**

## Requirements

- Python 3.9+
- streamlit
- plotly
- pandas
- numpy
