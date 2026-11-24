# RCA Activity 2: Binary Classification Using Logistic Regression

## Project title
**Breast Cancer Diagnosis Prediction Using Logistic Regression**

## Objective
Train a Logistic Regression model for a binary classification problem, predict probabilities and labels, evaluate classification performance, compare a majority-class baseline, and study decision thresholds.

## Dataset
- **Name:** Wisconsin Diagnostic Breast Cancer Dataset
- **Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic)
- **Loaded using:** `sklearn.datasets.load_breast_cancer`
- **Size:** 569 records and 30 numerical features
- **Target mapping:** Malignant = positive class (1); Benign = negative class (0)
- A separate CSV upload is not required because Scikit-learn loads the dataset.

## Work included
1. Dataset inspection, summary statistics and data-quality checks.
2. Class distribution chart and balance discussion.
3. Stratified 80:20 train/test split.
4. Feature scaling within a Pipeline to prevent data leakage.
5. Sigmoid function explanation and plot.
6. Logistic Regression training, intercept and coefficient interpretation.
7. Predicted probabilities and class labels.
8. Confusion matrix with TP, FP, FN and TN explanation.
9. Accuracy, precision, recall, specificity, F1-score and classification report.
10. Majority-class baseline comparison.
11. ROC curve and ROC-AUC.
12. Threshold comparison at 0.3, 0.5 and 0.7.
13. Training-versus-test comparison.
14. Decision-behaviour plot and one synthetic example prediction.
15. Decision log, limitations and conclusion.

## How to run
1. Open the notebook in Google Colab or Jupyter Notebook.
2. Run all cells from top to bottom.
3. The dataset is loaded through Scikit-learn; a separate CSV upload is not needed. Internet access may be required on first load.
4. Review the generated outputs and complete the decision log and conclusion using your own results.
5. Save/download the executed `.ipynb` notebook with visible outputs.

## Requirements
- Python 3
- pandas, numpy, matplotlib, seaborn, scikit-learn

Install packages if needed:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

## Important limitation
This is an educational project, not a medical diagnostic tool. A false negative means a malignant case is predicted as benign, so malignant recall is important. Threshold selection must be justified using the measured precision/recall trade-off and false-negative count. The model must not be used on its own for diagnosis or treatment decisions.

## GitHub profile
[https://github.com/complexiota](https://github.com/complexiota)

## Submission
Create a separate **PUBLIC** GitHub repository for Activity 2. Include the executed notebook and this `README.md`. Use a repository name that identifies Activity 2 and your roll number. Do not upload confidential data, passwords or API keys. Submit the public repository URL through the method announced by faculty.

## References
- [UCI Breast Cancer Wisconsin (Diagnostic)](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic)
- [Scikit-learn dataset documentation](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html)
- [Scikit-learn Logistic Regression documentation](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression)
