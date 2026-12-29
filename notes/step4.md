Understand the business problem
We are building an APS sensor fault detection and predictive maintenance system for Scania trucks.

APS stands for Air Pressure System, which supports important truck functions such as braking.
Attribute	Description
Project	Scania APS failure prediction
Problem type	Binary classification
Input	Numerical sensor measurements
Target column	class
Positive class	APS-related failure (pos)
Negative class	Failure unrelated to APS (neg)
Business objective	Minimise misclassification costs
Business cost
The original dataset defines the following misclassification costs:
Prediction	Actual condition	Cost units
No APS failure	No APS failure	0
APS failure	APS failure	0
APS failure	No APS failure	10
No APS failure	APS failure	500
Cost of incorrect predictions
False positive

10


False negative

500


Missing an actual APS failure costs 50 times more than a false alarm.
Our primary objective is not simply to achieve high accuracy. It is to minimise the total business cost.
\[
\text{Total Cost} = (10 \times FP)+(500 \times FN)
\]

Later, we will use this formula for model evaluation and threshold optimisation.


[ ] Understand the business problem
[ ] Understand false positive and false negative costs
[ ] Download the original Scania APS dataset
[ ] Update and execute template.py
[ ] Place CSV files inside data/raw/
[ ] Update .gitignore
[ ] Install runtime and development dependencies
[ ] Create the data understanding notebook
[x] Verify dataset dimensions and target distribution  