from pathlib import Path
import pandas as pd
from tabulate import tabulate

# ===============================================================================
# Case Study 1 - Medicare Reimbursements in Midwest
# ===============================================================================
# Import file into a data frame
# Explore the data  
# ===============================================================================

# Path to your CSV file
# file_path = "../data/raw/medicare_provider_service_2024.csv"
file_path = Path(__file__).resolve().parent.parent / "data" / "raw" / "medicare_provider_service_2024.csv"

# Load the first 10 rows into a dataframe
df = pd.read_csv(file_path, nrows=10, dtype=str)

# Display the data
print(tabulate(df.head(), headers='keys', tablefmt='psql'))
# print(df.to_string(index=False))