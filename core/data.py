from pathlib import Path
import urllib.request

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_URL = "https://media.githubusercontent.com/media/StackExchange/Survey/main/packages/archive/2026/survey_results_public.csv"
RAW_FILE = DATA_DIR / "survey_results_public.csv"
SLIM_FILE = DATA_DIR / "survey_2026_slim.parquet"

COLUMNS = [
    "ResponseId", "Country", "Employment", "Currency", "Compensation",
    "WorkExp", "Role", "ICorPM", "CodeMain", "WorkSetting", "OrgSize", "Industry", "Age",
]


def download_raw():
    if not RAW_FILE.exists():
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(RAW_URL, RAW_FILE)
    return RAW_FILE


def load_survey():
    if SLIM_FILE.exists():
        return pd.read_parquet(SLIM_FILE)
    raw = pd.read_csv(download_raw(), usecols=COLUMNS, low_memory=False)
    raw.to_parquet(SLIM_FILE, index=False)
    return raw
