# 📊 Sales Dashboard (Streamlit + Plotly)

An interactive sales analytics dashboard built with **Streamlit** and **Plotly**.

## Features

- **Revenue KPI** and **Profit KPI** cards (plus Orders, Margin %, Avg Order Value)
- **Sales by Region** — bar chart
- **Sales by Category** — donut chart
- **Monthly Trend** — revenue vs profit line chart
- **Top Products** — horizontal bar chart of top 10 products
- **Region x Category Heatmap**
- **Interactive filters**: date range, region, category, product (sidebar)
- Raw data table with CSV export

## Project Structure

```
sales_dashboard/
├── app.py                     # Main Streamlit application
├── generate_data.py           # Script that generated the sample dataset
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── .gitignore
├── .streamlit/
│   └── config.toml            # Streamlit theme/server config
└── data/
    └── sales_data.csv         # Sample sales dataset (3,000 rows)
```

## 1. Prerequisites

- Python 3.9+ installed
- VS Code (recommended) with the Python extension
- pip (comes with Python)

## 2. Setup — Step by Step (VS Code)

### Step 1: Open the project folder
Unzip the project, then in VS Code: `File → Open Folder...` → select `sales_dashboard`.

### Step 2: Create a virtual environment
Open the VS Code integrated terminal (`` Ctrl+` `` / `` Cmd+` ``) and run:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

VS Code may prompt: *"Select the newly created virtual environment"* — click **Yes** (or select it via `Ctrl+Shift+P → Python: Select Interpreter → venv`).

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the dashboard

```bash
streamlit run app.py
```

### Step 5: View it in your browser

Streamlit will automatically open a browser tab. If it doesn't, open manually:

```
Local URL:   http://localhost:8501
Network URL: http://<your-ip>:8501
```

Terminal output will look like:

```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

### Step 6: Interact
Use the **sidebar filters** (date range, region, category, product) — all KPIs and charts update live.

To stop the server: press `Ctrl+C` in the terminal.

## 3. Using Your Own Data

Replace `data/sales_data.csv` with your own file, keeping these columns
(rename in `app.py` if your column names differ):

| Column      | Type   | Description            |
|-------------|--------|-------------------------|
| Order_ID    | string | Unique order identifier |
| Order_Date  | date   | Order date (YYYY-MM-DD) |
| Region      | string | Sales region             |
| Category    | string | Product category         |
| Product     | string | Product name              |
| Quantity    | int    | Units sold                |
| Sales       | float  | Revenue amount            |
| Profit      | float  | Profit amount             |

Or regenerate the sample dataset any time:

```bash
python generate_data.py
```

## 4. Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Sales Dashboard"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## 5. Deploy (optional)

- **Streamlit Community Cloud**: connect your GitHub repo at https://share.streamlit.io, point it to `app.py`, and deploy for free.
- **Docker**: containerize with a simple `Dockerfile` running `streamlit run app.py --server.port=8501 --server.address=0.0.0.0`.

## Troubleshooting

| Issue | Fix |
|---|---|
| `streamlit: command not found` | Activate your virtual environment first |
| Port 8501 already in use | Run `streamlit run app.py --server.port 8502` |
| Blank/white page | Hard refresh browser, or check terminal for errors |
| Module not found | Re-run `pip install -r requirements.txt` inside the activated venv |

---
Built with ❤️ using Streamlit & Plotly.
