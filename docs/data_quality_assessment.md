# Data Quality Assessment

## Medicare Reimbursement Analysis

### 1. Dataset Profile

#### 1.1 Dataset Dimensions

- Records: 1,393,691
- Columns: 28
- Reporting Year: 2024

#### 1.2 Data Types

- Numeric Fields: 10
- Categorical Fields: 17
- Identifier Fields: 1

#### 1.3 Descriptive Statistics

REIMBURSEMENT METRICS
       Avg_Mdcr_Pymt_Amt  Avg_Sbmtd_Chrg     Tot_Srvcs
count       1.393691e+06    1.393691e+06  1.393691e+06
mean        7.724293e+01    4.275640e+02  2.120336e+02
std         2.300911e+02    1.502043e+03  4.494810e+03
min         0.000000e+00    1.250000e-04  8.500000e+00
25%         2.030732e+01    8.033333e+01  2.000000e+01
50%         5.173765e+01    1.800000e+02  4.100000e+01
75%         8.729947e+01    3.590000e+02  1.070000e+02
max         4.294370e+04    9.999999e+04  3.498636e+06

#### 1.4 Geographic Distribution

Rndrng_Prvdr_State_Abrvtn

- IL    398,229
- OH    347,838
- MI    277,948
- IN    198,508
- WI    171,168
- 1,393,691: Records containing state abbreviation.
- 5: Distinct place-of-service categories, matching filter (IN,IL,MI,OH,WI).
- IL: Most frequently occurring state abbreviation (Illinois).
- 398,229: Records belonging to state IL.

#### 1.5 Procedure Distribution

HCPCS_Cd

- 1,393,691: Records containing a HCPCS code.
- 4083: Distinct HCPCS codes appearing in that column.
- 99214: Most frequently occurring HCPCS code - "Established patient office or other outpatient visit with moderate level of decision making, if using time, 30 minutes or more"
- 81,321: Number of records containing code 99214.

#### 1.6 Initial Findings

All 1,393,691 records have values in state and HCPCS columns.
Both state and HCPCS columns show substantial variation.

### 2. Missing Values and Inconsistencies

#### 2.1 Missing Values

- Total records: 63,502 missing provider first name (blank for entity type "O", organizations)
- 501,701 missing provider middle initial (blank for entity type "O", organizations)
- 152,517 missing provider credentials (blank for entity type "O", organizations)
- 1,118,770 missing provider street address 2
- 431 missing RUCA and RUCA description
- Columns containing missing values: Rndrng_Prvdr_First_Name, Rndrng_Prvdr_MI, Rndrng_Prvdr_Crdntls, Rndrng_Prvdr_St2, Rndrng_Prvdr_RUCA, Rndrng_Prvdr_RUCA_Desc
- Fields most affected: Rndrng_Prvdr_St2 (80.27%), Rndrng_Prvdr_MI (35.99%), Rndrng_Prvdr_Crdntls (10.94%)
- Initial assessment: While it would interesting to analyze the discrepency between percentages of missing first name, middle initial and credentials with regard to entity type, we may not need these fields for this case study.

#### 2.2 Duplicate Records

- Exact duplicate records: 0
- Potential duplicate identifiers: Rndrng_NPI, Rndrng_Prvdr_Last_Org_Name, Rndrng_Prvdr_First_Name, HCPCS_Cd, Place_Of_Srvc 
- Initial assessment: Grouping and counting with all the identifiers confirms no duplicates.

#### 2.3 Geographic Consistency

- Expected states: IL, IN, MI, OH, WI
- Unexpected state values: None
- Initial assessment: State values match our filter from the CMS site export.

#### 2.4 Numeric Validity

- Negative payment amounts: 0
- Zero payment amounts: 17
- Invalid numeric values: 0
- Unusual values requiring investigation:
  - Maximum Avg_Mdcr_Pymt_Amt: 42,943
  - Maximum Avg_Sbmtd_Chrg: 99,999.99
  - 17 records with zero Medicare payment amounts
- Initial assessment: Zero-payment records and extreme values
  will be investigated before determining whether exclusions
  or other transformations are necessary.

#### 2.5 Categorical Consistency - Rndrng_Prvdr_State_Abrvtn, HCPCS_Cd, Place_Of_Srvc

- Unexpected categorical values: None
- HCPCS formatting issues: None
- Other inconsistencies: None

#### 2.6 Data Type Consistency

- Fields requiring type conversion: Rndrng_NPI to str, to preserve identifier semantics and support consistent grouping and joins.
- Identifier fields requiring preservation: None
- Other observations: Other fields are numeric or string as expected

#### 2.7 Summary of Findings

- The data appears complete enough to support the analysis.
- No inconsistencies yet detected that could distort the results.
- Requires converting Rndrng_NPI to str.

### 3. Required Transformations

#### 3.1 Data Type Conversion

- Convert Rndrng_NPI from int64 to string.
- Preserve HCPCS_Cd as a string identifier.
- Retain numeric data types for payment amounts,
  submitted charges, and service counts.

#### 3.2 Column Selection

Create an analysis-ready dataset containing fields
necessary for geographic reimbursement comparisons.

Retain:

- Rndrng_NPI
- Rndrng_Prvdr_State_Abrvtn
- Rndrng_Prvdr_Type
- HCPCS_Cd
- HCPCS_Desc
- Place_Of_Srvc
- Tot_Srvcs
- Avg_Sbmtd_Chrg
- Avg_Mdcr_Pymt_Amt

Exclude fields unrelated to the primary analytical
objectives from the analysis-ready dataset.

The original dataset will remain unchanged.

#### 3.3 Missing Values

No imputation is currently required for the primary
analytical fields.

Missing values in nonessential provider information
will be preserved in the original dataset.

#### 3.4 Duplicate Records

No exact duplicate records were identified.

No duplicate removal is currently necessary.

#### 3.5 Geographic Filtering

Retain records for:

- Illinois (IL)
- Indiana (IN)
- Michigan (MI)
- Ohio (OH)
- Wisconsin (WI)

The source dataset already contains only these states.

#### 3.6 Outlier Handling

Unusually high Medicare payment amounts and submitted
charges were identified during profiling.

These values will be investigated before determining
whether corrective action is necessary.

No automatic outlier removal will be performed.

#### 3.7 Analytical Transformations

Service-weighted average Medicare payments will be calculated
using Tot_Srvcs as the weighting field.

Because CMS indicates that service-counting methods may vary
between procedures, weighted averages will primarily be
calculated within comparable HCPCS codes and place-of-service
categories.

Geographic comparisons will be performed across the five
selected states using consistent procedure definitions.

Aggregating payments across different HCPCS codes will require
additional consideration of procedure mix and service units.

#### 3.8 Data Preservation

The original CMS dataset will remain unchanged.

All transformations will be performed using reproducible
Python scripts.

The resulting analysis-ready dataset will be saved
separately from the raw data.

#### 3.9 Transformation Summary

The dataset appears suitable for analysis without
extensive cleaning.

Primary preparation activities will involve:

- Identifier type conversion (Rndrng_NPI to str)
- Analytical column selection
- Preserve 17 zero-payment records pending investigation
- Investigate extreme payment values.
- Use service-weighted averages within comparable procedure groups.
- Preserve the original dataset.

No missing-value imputation or duplicate removal
is currently planned.
