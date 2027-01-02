# Medicare Reimbursement Analysis

## Project Overview

Business Question:
How do Medicare reimbursement amounts for selected
outpatient procedures vary across Midwestern states?

## Project Status

Current Phase: Analyze
Target Completion: January 5, 2027

## 1. Define

### 1.1 Tasks

- [x] Select the case study topic
- [x] Identify the business problem
- [x] Define the primary research question
- [x] Identify stakeholders and audience
- [x] Identify and evaluate public datasets
- [x] Establish analytic metrics
- [x] Select tools and technologies
- [x] Complete the case study definition table

### 1.2 Notes

### 1.3 Decisions

### 1.4 Deliverables

[Case Study Definition](docs/Case%20Study%20Definition.docx)

## 2. Prepare

### 2.1 Tasks

#### Repository and Raw Data

- [x] Create repository project
- [x] Establish folder structure
- [x] Download and inspect dataset
- [x] Document data source and limitations

#### Data Quality Assessment

- [x] Profile dataset
- [x] Identify missing values and consistencies
- [x] Determine necessary transformations

#### Data Processing

- [x] Clean and transform data
- [x] Validate results
- [x] Save tranformation scripts
- [x] Document preparation process

### 2.2 Notes

### 2.3 Decisions

### 2.4 Deliverables

[Raw Data](/data/raw/medicare_provider_service_2024.csv)
[Data Source Document](/docs/data_source.md)
[Data Quality Assessment](/docs/data_quality_assessment.md)
[Analysis-ready Data](/data/processed/medicare_analysis_ready_2024.csv) in /data
[Transformation Scripts](/python/transform_medicare.py) in /scripts
[Data Preparation Document](/docs/data_preparation.md)

## 3. Analyze

### 3.1 Tasks

#### Analysis Scripts

- [x] Import prepared data into the analysis environment
- [x] Develop Python analysis
- [x] Calculate primary metrics

##### Our initial observations

Three patterns deserve attention:
1. Wisconsin has the highest average payment.
Wisconsin's service-weighted average Medicare payment is $44.86, compared with Illinois at $35.17.
2. Wisconsin also has the highest submitted charges.
Its average submitted charge is $234.22, compared with approximately $148 to $161 in the other states.
3. Service volume varies considerably.
Illinois has approximately 110 million reported services, compared with Wisconsin's 28.7 million.

#### Analytical Results

- [x] Investigate patterns and relationships
- [x] Compare results across selected categories
- [] Identify significant findings

##### Findings
Finding 1: Wisconsin presents an interesting contrast
Wisconsin has:
The highest average Medicare payment ($44.86).
The highest average submitted charge ($234.22).
The lowest payment-to-charge ratio (19.2%).
In other words, Wisconsin has the highest average payment, but that payment represents the smallest proportion of submitted charges.

Finding 2: Michigan has the highest payment-to-charge ratio
Michigan's ratio is 27.4%, despite having a lower average Medicare payment than Wisconsin.
This suggests that submitted charges and Medicare payments do not necessarily increase proportionally across states.

Finding 3: Illinois, Indiana, and Ohio are relatively similar
Their payment-to-charge ratios range from 23.4% to 24.3%.
That's a fairly narrow range compared with the differences involving Michigan and Wisconsin.

After restricting output to HCPCS 99214 and grouping by state, facility/non-facility:

Finding 4:
Illinois now has the highest average Medicare payment in both service settings.
Wisconsin, meanwhile:
Has the lowest facility payment.
Has the second-lowest office/non-facility payment.

Finding 5:
Across all five states, average payments for HCPCS 99214 are higher in office/non-facility settings than in facility settings.

Finding 6:
Wisconsin's submitted charges remain unusually high.
Wisconsin has the highest submitted charges, yet Illinois has the highest Medicare payments.
This reinforces our earlier observation that submitted charges and Medicare payments do not necessarily move together proportionally.

#### Analysis Summary

- [] Validate calculations
- [] Answer research questions
- [] Document findings and limitations

### 3.2 Notes

### 3.3 Decisions

### 3.4 Deliverables

[Metrics Data](/data/processed/state_metrics_2024.csv)
[Hcpcs 99214 Comparison](/data/processed/state_metrics_hcpcs_99214_2024.csv)
[Analytical Results Document](/docs/analytical_results.md)

## 4. Present

### 4.1 Tasks

#### Power BI Dashboard

- [] Design Power BI dashboard
- [] Create visualizations
- [] Add appropriate labels and explanatory text
- [] Validate visualized results

#### Completed Case Study Report

- [] Write executive summary
- [] Document methodology
- [] Present key findings
- [] Develop business recommendations

### 4.2 Notes

### 4.3 Decisions

### 4.4 Deliverables

## 5. Publish

### 5.1 Tasks

#### Project Repository

- [] Finalize project README
- [] Upload scripts and supporting artifacts
- [] Add dashboard screenshots
- [] Document data sources and limitations
- [] Test repository links

#### Portfolio and Updated Profiles

- [] Update central portfolio README
- [] Link completed case study
- [] Update Github profile
- [] Update LinkedIn profile
- [] Review finished portfolio

### 5.2 Notes

### 5.3 Decisions

### 5.4 Deliverables

## Key Findings

To be completed.

## Recommendations

To be completed.

## References

To be completed.
