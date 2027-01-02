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

# Validate state-level service totals
validation_totals = (
    df.groupby("Rndrng_Prvdr_State_Abrvtn")["Tot_Srvcs"]
    .sum()
    .sort_index()
)

reported_totals = (
    state_metrics.set_index("Rndrng_Prvdr_State_Abrvtn")["Total_Services"]
    .sort_index()
)

import numpy as np

assert np.allclose(
    validation_totals,
    reported_totals,
    rtol=1e-10,
    atol=1e-6
), "State service totals do not match!"

print("PASS: State-level service totals validated.")

# Independently calculate weighted averages by state
validation = df.groupby("Rndrng_Prvdr_State_Abrvtn").apply(
    lambda g: pd.Series({
        "Payment": (
            (g["Avg_Mdcr_Pymt_Amt"] * g["Tot_Srvcs"]).sum()
            / g["Tot_Srvcs"].sum()
        ),
        "Charge": (
            (g["Avg_Sbmtd_Chrg"] * g["Tot_Srvcs"]).sum()
            / g["Tot_Srvcs"].sum()
        )
    }),
    include_groups=False
)

# Align original results by state
original = state_metrics.set_index(
    "Rndrng_Prvdr_State_Abrvtn"
)

# Validate payment averages
assert np.allclose(
    validation["Payment"],
    original["Avg_Medicare_Payment"],
    rtol=1e-10
), "Payment averages do not match!"

# Validate charge averages
assert np.allclose(
    validation["Charge"],
    original["Avg_Submitted_Charge"],
    rtol=1e-10
), "Charge averages do not match!"

print("PASS: Weighted payment averages validated.")
print("PASS: Weighted charge averages validated.")

# Independently validate payment-to-charge ratios
validation_ratios = (
    validation["Payment"] / validation["Charge"]
)

original_ratios = original["Payment_Charge_Ratio"]

assert np.allclose(
    validation_ratios,
    original_ratios,
    rtol=1e-10
), "Payment-to-charge ratios do not match!"

print("PASS: Payment-to-charge ratios validated.")

# Independently validate HCPCS 99214 calculations
hcpcs_validation = (
    hcpcs_99214.groupby(
        ["Rndrng_Prvdr_State_Abrvtn", "Place_Of_Srvc"]
    )
    .apply(
        lambda g: pd.Series({
            "Total_Services": g["Tot_Srvcs"].sum(),
            "Avg_Medicare_Payment": (
                (g["Avg_Mdcr_Pymt_Amt"] * g["Tot_Srvcs"]).sum()
                / g["Tot_Srvcs"].sum()
            ),
            "Avg_Submitted_Charge": (
                (g["Avg_Sbmtd_Chrg"] * g["Tot_Srvcs"]).sum()
                / g["Tot_Srvcs"].sum()
            )
        }),
        include_groups=False
    )
    .sort_index()
)

# Align original HCPCS results
hcpcs_original = (
    hcpcs_comparison.set_index(
        ["Rndrng_Prvdr_State_Abrvtn", "Place_Of_Srvc"]
    )
    .sort_index()
)

# Validate all three metrics
for column in [
    "Total_Services",
    "Avg_Medicare_Payment",
    "Avg_Submitted_Charge"
]:
    assert np.allclose(
        hcpcs_validation[column],
        hcpcs_original[column],
        rtol=1e-10
    ), f"HCPCS validation failed: {column}"

    print(f"PASS: HCPCS 99214 {column} validated.")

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
