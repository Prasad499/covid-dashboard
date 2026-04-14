# COVID-19 Data Analysis Dashboard

A Python-based data analysis and visualization project that explores global COVID-19 trends including case growth, death rates, and vaccination progress across multiple countries.

---

## Dashboard Preview

> Run the project to generate charts in the `charts/` folder.

Charts generated:
- `covid_dashboard.png` — 4-panel global overview
- `india_deep_dive.png` — Country-level daily case and vaccination trends

---

## Features

- Multi-country COVID-19 trend analysis
- Line charts for total case progression over time
- Bar chart comparing death rates by country
- Heatmap of monthly new cases (last 6 months)
- Vaccination progress comparison
- Country-level deep dive with 7-day rolling average
- Clean, modular code — easy to extend

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Core language |
| Pandas | Data loading & cleaning |
| Matplotlib | Charts & dashboard layout |
| Seaborn | Styled visualizations |
| NumPy | Numerical operations |

---

## Project Structure

```
covid_dashboard/
├── dashboard.py        # Main script — run this
├── requirements.txt    # Dependencies
├── README.md           # Project documentation
├── data/               # Place your CSV dataset here
│   └── owid-covid-data.csv  (download separately)
└── charts/             # Auto-generated output charts
```

---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/covid-dashboard.git
cd covid-dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. (Optional) Download real dataset
Get the Our World in Data COVID dataset:
```
https://ourworldindata.org/covid-deaths
```
Place the CSV file at `data/owid-covid-data.csv` and update `load_data()` in `dashboard.py`:
```python
df = pd.read_csv("data/owid-covid-data.csv")
```

### 4. Run the dashboard
```bash
python dashboard.py
```

Charts will be saved to the `charts/` folder automatically.

---

## Key Insights (Sample Data)

- Tracks 5 countries: India, USA, Brazil, UK, Germany
- Visualizes 365 days of daily case and vaccination data
- Highlights countries with highest and lowest death rates
- Shows monthly case surges via heatmap

---

## Future Improvements

- [ ] Add interactive charts using Plotly
- [ ] Connect to live API (disease.sh or OWID)
- [ ] Add state-level India breakdown
- [ ] Export summary report as PDF

---

## Author

**Prasad**
B.Tech — Computer Science
Aspiring Data Analyst | Andhra Pradesh, India

---

## License

MIT License — free to use and modify.
