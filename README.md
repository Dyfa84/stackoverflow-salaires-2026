# Developer salaries in France in 2026

Streamlit analytics app on the **Stack Overflow Developer Survey 2026**, for a sponsor of the French market: **Apec** (the French association that advises managers and young graduates on careers and pay).

Group: FARES Fady (axis 1) and MORCIANO Cédric (axis 2).

Live app: https://dyfa84-stackoverflow-salaires-2026-dashboard-d5usnb.streamlit.app

## Message for Apec

In France, experience is what changes a developer's pay the most: the median pay goes from €32,500 (0 to 2 years of experience) to €75,000 (21 years and more).

## What the app contains

- **Dashboard**: the message, the key figures and the median pay by experience.
- **Axis 1, experience and role** (Fady): pay by experience, role and management.
- **Axis 2, remote work and company** (Cédric): pay by work setting, company size and industry.

Every figure shows its population: who, which year, how many respondents.

## Run the app from a fresh clone

Python 3.11 to 3.14.

```bash
git clone <repository-url>
cd stackoverflow-salaires-2026
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run Dashboard.py
```

On Windows, replace the `source .venv/bin/activate` line with `.venv\Scripts\activate`.

On the first run, the app downloads the 2026 data (about 120 MB) into `data/`, then keeps a light version (`data/survey_2026_slim.parquet`). The data is never committed to the repository.

## Exploration notebooks

In `notebooks/`: the shared exploration and one exploration per axis. To run them: `pip install jupyter matplotlib`, then `jupyter notebook`.

## Documentation

- [ARCHITECTURE.md](ARCHITECTURE.md): features, files, data flow, cache and session data.
- [docs/population.md](docs/population.md): population, grouping of the answers and limitations.

## Source

Stack Overflow Developer Survey 2026, ODbL licence. Respondents are volunteers who answered an online survey: the figures describe the respondents, not all developers in France.
