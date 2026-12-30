# Data Source Documentation

## Medicare Reimbursement Analysis

### 1. Dataset Information

- **Dataset Name:** Medicare Physician & Other Practitioners by Provider and Service
- **Data Provider:** Centers for Medicare & Medicaid Services (CMS)
- **Source URL:** https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service
- **Reporting Year:** 2024
- **Download Date:** 2026-12-30

### 2. File Information

- **Original Filename:** medicare_provider_service_2024.csv
- **File Format:** CSV
- **File Size:** 454 MB
- **Storage Location:** /data/raw/medicare_provider_service_2024.csv
- **Number of Columns:** 28
- **Number of Records:** 1,393,691

### 3. Dataset Scope

The dataset was obtained from the CMS public data repository
to investigate geographic variations in Medicare reimbursement
amounts across selected Midwestern states.

**Geographic Scope:**
- Illinois
- Indiana
- Michigan
- Ohio
- Wisconsin

**Filters Applied:**
- Provider State: IN, IL, MI, OH, WI
- Reporting Year: 2024
- Additional Filters: None

### 4. Relevant Fields

The following fields have been identified as potentially
relevant to the analysis:

| Field | Purpose |
|-------|---------|
| Rndrng_Prvdr_State_Abrvtn (Provider State) | Geographic comparison |
| HCPCS_Cd (HCPCS Code) | Identification of medical services |
| Avg_Mdcr_Pymt_Amt (Average Medicare Payment) | Primary reimbursement metric |
| Avg_Sbmtd_Chrg (Average Submitted Charge) | Comparison of charges and payments |
| Tot_Srvcs (Number of Services) | Service utilization and weighting |


### 5. Initial Observations

- **Dataset Structure:** Comma-delimited, quoted text, tabular data
- **Data Types:** The dataset contains numeric fields representing
  Medicare payment amounts, submitted charges, and service counts.
  Categorical fields identify provider geography, medical procedures,
  and provider specialties.
- **Geographic Coverage:** IN, IL, MI, OH, WI
- **Data Completeness:** The dataset contains the information necessary to investigate geographic variations in Medicare payments.
- **Potential Issues:** None

### 6. Preliminary Assessment

The dataset was selected because it provides Medicare
payment information that may support comparisons across
geographic regions.

Further assessment will determine whether the available
records and fields adequately support the business question.

### 7. Data Integrity

The original exported CSV will be preserved without
modification. Any subsequent cleaning or transformations
will be performed on separate working copies.

Data quality findings and preparation procedures will
be documented separately.