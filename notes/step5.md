Create EDA notebook and step5.md
[ ] Load training dataset
[ ] Analyse dataset structure
[ ] Analyse missing values
[ ] Investigate duplicate records
[ ] Analyse class imbalance
[ ] Calculate naive model baseline
[ ] Identify constant features
[ ] Analyse distributions and skewness
[ ] Analyse potential outliers
[ ] Analyse feature correlations
[ ] Analyse relationships with target
[ ] Document actual EDA findings
[ ] Commit and push to GitHub

Objectives of EDA
During this step, we will investigate the following:
Analysis	Purpose
Dataset structure	Verify rows, columns and data types
Missing values	Identify incomplete sensor measurements
Duplicate records	Identify repeated observations
Class imbalance	Understand failure frequency
Constant features	Identify features with no variation
Feature distributions	Understand sensor behaviour
Outliers	Identify unusual measurements
Correlation	Identify relationships between features
Target relationships	Understand features associated with failures
We will document our findings and use them later when implementing the data validation and transformation components.

Document EDA findings
At the bottom of your notebook, create a Markdown cell containing the following table. Fill in the results based on your actual outputs.
Observation	Finding	Future action
Missing values	Record actual results	Evaluate imputation strategies
High missing features	Record feature names	Investigate predictive usefulness
Duplicate records	Record actual count	Investigate before removal
Class imbalance	59:1	Evaluate cost-sensitive learning
Constant features	Record actual count	Evaluate feature removal
Outliers	Record observations	Investigate failure relationships
Skewness	Record observations	Evaluate transformations
High correlation	Record feature pairs	Evaluate feature redundancy
Missingness by class	Record differences	Evaluate missing indicators
The purpose of EDA is to generate findings that influence engineering decisions, not simply to produce graphs.