from pathlib import Path
import pandas as pd

# Establish project directories
project_dir = Path(__file__).resolve().parent.parent

input_file = (
    project_dir / "data" / "raw"
    / "medicare_provider_service_2024.csv"
)

output_file = (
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

# Select analytical columns
columns = [
    "Rndrng_NPI",
    "Rndrng_Prvdr_State_Abrvtn",
    "Rndrng_Prvdr_Type",
    "HCPCS_Cd",
    "HCPCS_Desc",
    "Place_Of_Srvc",
    "Tot_Srvcs",
    "Avg_Sbmtd_Chrg",
    "Avg_Mdcr_Pymt_Amt"
]

df_clean = df[columns].copy()

# Preserve original data values
# No duplicate removal or missing-value imputation

# Create output directory if necessary
output_file.parent.mkdir(parents=True, exist_ok=True)

# Save analysis-ready dataset
df_clean.to_csv(output_file, index=False)

print("Transformation completed.")
print("Original records:", len(df))
print("Processed records:", len(df_clean))
print("Processed columns:", len(df_clean.columns))
print("Output:", output_file)



# Data validation of exported file

print("\nDATA VALIDATION")

# Load processed data
df = pd.read_csv(
    output_file,
    low_memory=False
)


# 1. Verify record count
assert len(df_clean) == len(df), "Record count mismatch"

# 2. Verify column count
assert len(df_clean.columns) == 9, "Unexpected column count"

# 3. Verify identifiers
assert pd.api.types.is_string_dtype(df_clean["Rndrng_NPI"])
assert pd.api.types.is_string_dtype(df_clean["HCPCS_Cd"])

# 4. Verify geographic coverage
expected_states = {"IL", "IN", "MI", "OH", "WI"}

assert set(df_clean["Rndrng_Prvdr_State_Abrvtn"]) == expected_states

# 5. Verify payment values
assert df_clean["Avg_Mdcr_Pymt_Amt"].equals(
    df["Avg_Mdcr_Pymt_Amt"]
)

# 6. Verify zero-payment records
zero_payments = (df_clean["Avg_Mdcr_Pymt_Amt"] == 0).sum()

assert zero_payments == 17, "Zero-payment count mismatch"

print("All validation checks passed!")

