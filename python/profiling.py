from pathlib import Path
import pandas as pd

file_path = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "raw"
    / "medicare_provider_service_2024.csv"
)

df = pd.read_csv(file_path, low_memory=False)