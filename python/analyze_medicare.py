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

output_file = (
    project_dir / "data" / "processed"
    / "state_metrics_2024.csv"
)

output_file_hcpcs_99214 = (
    project_dir / "data" / "processed"
    / "state_metrics_hcpcs_99214_2024.csv"
)

# DATA IMPORT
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

print("\nDATA TYPE")
print(df.dtypes)

# STATE-LEVEL AGGREGATION
# Group records by state and count the number of records
state_counts = (
    df.groupby("Rndrng_Prvdr_State_Abrvtn")
      .size()
      .reset_index(name="Record_Count")
)

print(state_counts)

# PRIMARY METRICS
# Calculate weighted values for each record
df["Weighted_Payment"] = (
    df["Avg_Mdcr_Pymt_Amt"] * df["Tot_Srvcs"]
)

df["Weighted_Charge"] = (
    df["Avg_Sbmtd_Chrg"] * df["Tot_Srvcs"]
)

# Aggregate metrics by state
state_metrics = (
    df.groupby("Rndrng_Prvdr_State_Abrvtn")
    .agg(
        Total_Services=("Tot_Srvcs", "sum"),
        Total_Weighted_Payment=("Weighted_Payment", "sum"),
        Total_Weighted_Charge=("Weighted_Charge", "sum")
    )
    .reset_index()
)

# Calculate service-weighted averages
state_metrics["Avg_Medicare_Payment"] = (
    state_metrics["Total_Weighted_Payment"]
    / state_metrics["Total_Services"]
)

state_metrics["Avg_Submitted_Charge"] = (
    state_metrics["Total_Weighted_Charge"]
    / state_metrics["Total_Services"]
)

# Select final reporting columns
state_metrics = state_metrics[
    [
        "Rndrng_Prvdr_State_Abrvtn",
        "Avg_Medicare_Payment",
        "Avg_Submitted_Charge",
        "Total_Services"
    ]
]

print(state_metrics.round(2).to_string())


# Calculate payment-to-charge ratio by state
state_metrics["Payment_Charge_Ratio"] = (
    state_metrics["Avg_Medicare_Payment"]
    / state_metrics["Avg_Submitted_Charge"]
)

# Display state metrics
print(
    state_metrics[
        [
            "Rndrng_Prvdr_State_Abrvtn",
            "Avg_Medicare_Payment",
            "Avg_Submitted_Charge",
            "Payment_Charge_Ratio"
        ]
    ].round(3).to_string()
)

# Filter for HCPCS code 99214
hcpcs_99214 = df[df["HCPCS_Cd"] == "99214"].copy()


# Calculate weighted payment and charge values
hcpcs_99214["Weighted_Payment"] = (
    hcpcs_99214["Avg_Mdcr_Pymt_Amt"] * hcpcs_99214["Tot_Srvcs"]
)

hcpcs_99214["Weighted_Charge"] = (
    hcpcs_99214["Avg_Sbmtd_Chrg"] * hcpcs_99214["Tot_Srvcs"]
)

# Aggregate by state and place of service
hcpcs_comparison = (
    hcpcs_99214.groupby(
        ["Rndrng_Prvdr_State_Abrvtn", "Place_Of_Srvc"]
    )
    .agg(
        Total_Services=("Tot_Srvcs", "sum"),
        Total_Weighted_Payment=("Weighted_Payment", "sum"),
        Total_Weighted_Charge=("Weighted_Charge", "sum")
    )
    .reset_index()
)

# Calculate service-weighted averages
hcpcs_comparison["Avg_Medicare_Payment"] = (
    hcpcs_comparison["Total_Weighted_Payment"]
    / hcpcs_comparison["Total_Services"]
)

hcpcs_comparison["Avg_Submitted_Charge"] = (
    hcpcs_comparison["Total_Weighted_Charge"]
    / hcpcs_comparison["Total_Services"]
)

# Select reporting columns
hcpcs_comparison = hcpcs_comparison[
    [
        "Rndrng_Prvdr_State_Abrvtn",
        "Place_Of_Srvc",
        "Avg_Medicare_Payment",
        "Avg_Submitted_Charge",
        "Total_Services"
    ]
]

print(hcpcs_comparison.round(2).to_string())


# EXPORT RESULTS

# Create output directory if necessary
output_file.parent.mkdir(parents=True, exist_ok=True)

# Save analysis-ready dataset
state_metrics.to_csv(output_file, index=False)
# Save hcpcs comparison
hcpcs_comparison.to_csv(output_file_hcpcs_99214, index=False)

print("Metrics completed.")
print("Original records:", len(df))
print("Processed records:", len(state_metrics))
print("Processed columns:", len(state_metrics.columns))
print("Output:", output_file)
