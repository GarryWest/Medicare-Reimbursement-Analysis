from pathlib import Path
import pandas as pd

# ===============================================================================
# Case Study 1 - Medicare Reimbursements in Midwest
# Profiling
# ===============================================================================

file_path = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "raw"
    / "medicare_provider_service_2024.csv"
)

df = pd.read_csv(file_path, low_memory=False)

# Examine the structure
print("DATASET DIMENSIONS")
print(df.shape)

print("\nCOLUMN INFORMATION")
df.info()

print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Generate descriptive statistics
print("\nNUMERIC STATISTICS")
print(df.describe())

print("\nCATEGORICAL STATISTICS")
# print(df.describe(include=["object", "str"]))
# include all columns
print(df.describe(include=["object", "str"]).to_string())

# Examine geographic distribution
print("\nRECORDS BY STATE")

print(
    df["Rndrng_Prvdr_State_Abrvtn"]
    .value_counts(dropna=False)
)

# Examine relevant analytical fields
print("\nREIMBURSEMENT METRICS")

columns = [
    "Avg_Mdcr_Pymt_Amt",
    "Avg_Sbmtd_Chrg",
    "Tot_Srvcs"
]

print(df[columns].describe())


