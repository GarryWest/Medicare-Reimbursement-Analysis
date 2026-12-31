from pathlib import Path
import pandas as pd

# ===============================================================================
# Case Study 1 - Missing values and inconsistencies
# Check	Purpose
# 1. Missing values: 	        Identify nulls and blanks
# 2. Duplicate records: 	    Find potentially repeated observations
# 3. Geographic consistency:	Verify the five selected states
# 4. Numeric validity:      	Identify negative, zero, or invalid amounts
# 5. Categorical consistency:	Identify inconsistent codes and labels
# 6. Data type consistency: 	Verify that values have appropriate types
# ===============================================================================

file_path = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "raw"
    / "medicare_provider_service_2024.csv"
)

df = pd.read_csv(file_path, low_memory=False)

# 1. Missing values: 	        Identify nulls and blanks
print("\nMISSING VALUES BY COLUMN")

missing = df.isna().sum()

missing_pct = (missing / len(df)) * 100

missing_summary = pd.DataFrame({
    "Missing Count": missing,
    "Missing Percentage": missing_pct
})

print(missing_summary.to_string())

# 2. Duplicate records: 	    Find potentially repeated observations
print("\nDUPLICATE RECORDS")

duplicates = df.duplicated().sum()

print("Exact duplicate rows:", duplicates)

print("\nPOTENTIAL DUPLICATE PROVIDER-SERVICE RECORDS")

group_columns = [
    "Rndrng_NPI",
    "Rndrng_Prvdr_Last_Org_Name",
    "Rndrng_Prvdr_First_Name",
    "HCPCS_Cd",
    "Place_Of_Srvc",
]

duplicates = (
    df.groupby(group_columns, dropna=False)
    .size()
    .reset_index(name="Record_Count")
    .query("Record_Count > 1")
    .sort_values("Record_Count", ascending=False)
)

print(duplicates.to_string(index=False))
print("\nNumber of duplicate groups:", len(duplicates))

# 3. Geographic consistency:	Verify the five selected states
print("\nGEOGRAPHIC CONSISTENCY")

expected_states = ["IL", "IN", "MI", "OH", "WI"]

state_counts = df["Rndrng_Prvdr_State_Abrvtn"].value_counts(
    dropna=False
)

print(state_counts)

invalid_states = df[
    ~df["Rndrng_Prvdr_State_Abrvtn"].isin(expected_states)
]

print("Records with unexpected states:", len(invalid_states))

# 4. Numeric validity:      	Identify negative, zero, or invalid amounts
print("\nNUMERIC VALIDITY")

numeric_columns = [
    "Avg_Mdcr_Pymt_Amt",
    "Avg_Sbmtd_Chrg",
    "Tot_Srvcs"
]

for col in numeric_columns:

    values = pd.to_numeric(df[col], errors="coerce")

    print(f"\n{col}")
    print("Missing values:", values.isna().sum())
    print("Invalid numeric values:",
          (df[col].notna() & values.isna()).sum())
    print("Negative values:", (values < 0).sum())
    print("Zero values:", (values == 0).sum())
    print("Minimum:", values.min())
    print("Maximum:", values.max())

# 5. Categorical consistency:	Identify inconsistent codes and labels
print("\nCATEGORICAL CONSISTENCY")

categorical_columns = [
    "Rndrng_Prvdr_State_Abrvtn",
    "HCPCS_Cd",
    "Place_Of_Srvc"
]

for col in categorical_columns:

    print(f"\n{col}")
    print("Unique values:", df[col].nunique(dropna=True))
    print("Missing values:", df[col].isna().sum())

    print("Most common values:")
    print(df[col].value_counts(dropna=False).head(10))
    print("Least common values:")
    print(df[col].value_counts(dropna=False, ascending=True).head(10))

# 6. Data type consistency: 	Verify that values have appropriate types
print("\nDATA TYPE CONSISTENCY")

print(df.dtypes.to_string())
