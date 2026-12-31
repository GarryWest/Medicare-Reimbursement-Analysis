# Data Preparation

## Medicare Reimbursement Analysis

### 1. Overview

The purpose of data preparation was to create an analysis-ready
dataset from the 2024 CMS Medicare Physician & Other Practitioners
by Provider and Service dataset.

The preparation process focused on selecting relevant analytical
fields, preserving appropriate data types, and maintaining data
integrity for geographic reimbursement comparisons.

Python and pandas were used to perform the transformations
and validate the resulting dataset.

### 2. Input Data

- **Source:** Centers for Medicare & Medicaid Services (CMS)
- **Reporting Year:** 2024
- **Input File:** `data/raw/medicare_provider_service_2024.csv`
- **Original Records:** 1,393,691
- **Original Columns:** 28
- **Geographic Coverage:** IL, IN, MI, OH, WI

The original dataset was preserved without modification.

Additional source information is documented in
`docs/data_source.md`.

### 3. Transformation Process

#### 3.1 Data Import

The original CSV was imported using Python and pandas.

Explicit string data types were assigned to the following
identifier fields:

- `Rndrng_NPI`
- `HCPCS_Cd`

This prevents numeric interpretation of identifiers and
preserves their intended use for grouping and joining data.

#### 3.2 Column Selection

Nine columns were retained for the analysis-ready dataset:

| Column | Purpose |
|--------|---------|
| Rndrng_NPI | Provider identification |
| Rndrng_Prvdr_State_Abrvtn | Geographic comparison |
| Rndrng_Prvdr_Type | Provider specialty |
| HCPCS_Cd | Procedure identification |
| HCPCS_Desc | Procedure description |
| Place_Of_Srvc | Service setting |
| Tot_Srvcs | Service volume and weighting |
| Avg_Sbmtd_Chrg | Average submitted charges |
| Avg_Mdcr_Pymt_Amt | Average Medicare payment |

Columns unrelated to the primary analytical objectives
were excluded from the processed dataset.

#### 3.3 Missing Values

No missing-value imputation was performed.

The data quality assessment identified missing values
primarily in provider demographic and address fields
that were not required for the planned analysis.

#### 3.4 Duplicate Records

No duplicate records requiring removal were identified
during the data quality assessment.

All source records were retained.

#### 3.5 Numeric Values and Outliers

Original numeric values were preserved without rounding
or modification.

Seventeen records containing zero Medicare payment amounts
were retained.

Unusually high payment and submitted charge amounts were
also retained pending further investigation.

No automatic outlier removal was performed.

#### 3.6 Geographic Scope

The dataset was previously filtered to include:

- Illinois (IL)
- Indiana (IN)
- Michigan (MI)
- Ohio (OH)
- Wisconsin (WI)

No additional geographic filtering was necessary.

### 4. Output Data

The transformed dataset was exported to:

`data/processed/medicare_analysis_ready_2024.csv`

**Output Characteristics:**

- **Records:** 1,393,691
- **Columns:** 9
- **Format:** CSV
- **Identifier Types:** String
- **Numeric Precision:** Preserved
- **Zero-Payment Records:** 17

The processed dataset is stored separately from the
original source data.

### 5. Data Validation

Validation was performed using Python assertions after
the transformed CSV was saved.

The exported file was reloaded and used as the source
for validation checks.

#### Validation Results

| Validation Check | Result |
|------------------|--------|
| Record count matches source | Passed |
| Expected column count | Passed |
| NPI identifier type | Passed |
| HCPCS identifier type | Passed |
| Geographic coverage | Passed |
| Medicare payment values | Passed |
| Zero-payment record count | Passed |

All implemented validation checks passed.

The results indicate that the transformation preserved
the expected dataset structure, geographic coverage,
and Medicare payment values.

### 6. Reproducibility

The transformation and validation procedures are
implemented in:

`python/transform_medicare.py`

The script performs the following operations:

1. Loads the original CMS dataset.
2. Assigns appropriate identifier data types.
3. Selects the required analytical columns.
4. Exports the analysis-ready dataset.
5. Reloads the exported CSV.
6. Performs validation checks.

The original and processed CSV files are excluded from
GitHub version control because of their size.

The Python script and documentation are maintained
in the project repository to support reproducibility.

### 7. Remaining Considerations

The following items will be addressed during subsequent
analysis activities:

- Investigation of zero-payment records.
- Investigation of unusually high payment and charge amounts.
- Calculation of service-weighted average payments.
- Comparisons across consistent HCPCS codes and
  place-of-service categories.
- Appropriate formatting of payment values for reporting.

CMS documentation indicates that service-counting methods
may vary across procedures. Consequently, comparisons
using service counts will account for differences in
procedure definitions.

### 8. Preparation Summary

The data preparation process produced a reduced,
analysis-ready dataset containing the fields necessary
to investigate geographic variations in Medicare
reimbursement amounts.

No records were removed, and no missing values were
imputed. Original payment values were preserved.

All implemented validation checks passed, supporting
the use of the processed dataset for subsequent analysis.
