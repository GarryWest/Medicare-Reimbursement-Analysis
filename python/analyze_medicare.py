from pathlib import Path
import pandas as pd
# Import data/processed/medicare_analysis_ready_2024.csv.
# Explicitly preserve NPI and HCPCS as strings.
# Verify the imported dataset contains the expected records and columns.

# Establish project directories
project_dir = Path(__file__).resolve().parent.parent

input_file = (
    project_dir / "data" / "processed"
    / "medicare_analysis_ready_2024.csv"
)

# Load source data
df = pd.read_csv(
    input_file,
    dtype={
        "Rndrng_NPI": "string",
        "HCPCS_Cd": "string"
    },
    low_memory=False
)

# Examine the structure
print("DATASET DIMENSIONS")
print(df.shape)

print("\nCOLUMN INFORMATION")
df.info()

print("\nCOLUMN NAMES")
print(df.columns.tolist())