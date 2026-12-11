<div align="center">

# 🛡️ Risk Alert Classifier
### Customer Credit Risk Prediction | Machine Learning & Financial Analytics

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Imbalanced Learn](https://img.shields.io/badge/imbalanced--learn-6A5ACD?style=for-the-badge)

![Domain](https://img.shields.io/badge/Domain-Banking%20%26%20Finance-0A66C2?style=flat-square)
![Task](https://img.shields.io/badge/Task-Binary%20Classification-00897B?style=flat-square)
![Records](https://img.shields.io/badge/Records-4%2C600-blue?style=flat-square)
![Status](https://img.shields.io/badge/Status-Execution%20Pending-orange?style=flat-square)

*Turning customer financial and behavioral data into actionable credit risk insights.*

[Overview](#-project-overview) • [Dataset](#-dataset-overview) • [Workflow](#-machine-learning-workflow) • [Models](#-model-development) • [Setup](#-getting-started)

</div>

---

## 📌 Project Overview

Risk Alert Classifier is a supervised machine learning project designed to classify customers into low-risk and high-risk categories using financial, demographic and account activity indicators. It explores preprocessing, class imbalance, classification, hyperparameter optimization and business-oriented model evaluation through practical questions 7–27.

The primary objective is to identify high-risk customers while minimizing false negatives — cases where a high-risk customer is incorrectly classified as low risk.

## 🎯 Business Objectives

- 🔍 Identify potentially high-risk customers using historical customer attributes.
- ⚖️ Address class imbalance through four resampling techniques.
- 🌳 Compare linear and tree-based classification algorithms.
- 🎛️ Optimize model parameters using cross-validation.
- 📊 Evaluate predictive performance beyond accuracy alone.
- 🏦 Support risk review and prioritization rather than automated lending decisions.

## 📊 Dataset Overview

Source: supplied `credit_risk.csv`. Dataset origin and collection methodology were not provided.

| Metric | Value |
|:--|--:|
| Customer records | 4,600 |
| Total columns | 19 |
| Candidate input features (excluding ID and target) | 17 |
| Low-risk customers (0) | 4,043 (87.89%) |
| High-risk customers (1) | 557 (12.11%) |
| Columns with missing values | 7 |
| Total missing entries | 1,044 |
| Training / testing split | 80% / 20% |
| Expected training / testing records | 3,680 / 920 |
| Random seed | 42 |

### 📉 Class Distribution

```text
Low Risk  (0)  ███████████████████████████████████  87.89%
High Risk (1)  █████                                12.11%
```

A classifier that always predicts low risk would achieve approximately 87.89% accuracy on the full dataset while detecting none of the high-risk customers. This illustrates why recall matters.

### 🗂️ Feature Dictionary

| Category | Dataset columns |
|:--|:--|
| 🪪 Identifier | `customer_id` (excluded from inputs) |
| 👤 Demographics | `age`, `gender`, `region`, `employment_type` |
| 💰 Financial profile | `annual_income_inr`, `credit_score`, `credit_utilization_ratio`, `debt_balance_inr` |
| 💳 Payment behavior | `missed_payments_12m`, `avg_late_payment_days` |
| 🛒 Transaction activity | `monthly_transaction_count`, `monthly_spend_inr`, `cash_advance_count_6m`, `last_transaction_date` |
| 🔐 Account activity | `complaints_last_6m`, `failed_login_attempts_3m`, `account_tenure_months` |
| 🎯 Target | `risk_status` |

<details>
<summary>🧹 Missing value breakdown</summary>

| Feature | Missing entries |
|:--|--:|
| age | 140 |
| region | 102 |
| employment_type | 144 |
| annual_income_inr | 166 |
| credit_score | 216 |
| credit_utilization_ratio | 147 |
| monthly_spend_inr | 129 |

</details>

## 🔄 Machine Learning Workflow

```mermaid
flowchart TD
    A[Customer credit risk dataset] --> B[Feature and target identification]
    B --> C[Stratified train-test split]
    C --> D[Preprocessing and KNN imputation via prepare_data]
    D --> E[Logistic Regression baseline]
    D --> F[Training data resampling]
    D --> G[Decision Tree and Random Forest]
    F --> H[Resampled Logistic Regression models]
    G --> I[Randomized Search CV and Grid Search CV]
    E --> J[Evaluation on test data]
    H --> J
    I --> J
    G --> J
    J --> K[Recall, F1 and ROC-AUC comparison]
    K --> L[Final model selection and CSV reports]
```

## 🧠 Model Development

| Algorithm / configuration | Purpose |
|:--|:--|
| Logistic Regression | Baseline classifier |
| Logistic Regression + Random Under-Sampling | Reduce majority class size |
| Logistic Regression + Random Over-Sampling | Replicate minority examples |
| Logistic Regression + SMOTE | Generate synthetic minority examples |
| Logistic Regression + ADASYN | Adapt synthetic sampling toward difficult minority examples |
| Decision Tree | Learn nonlinear decision rules |
| Random Forest | Ensemble classification using 150 trees in the untuned model |
| Tuned Decision Tree | Randomized Search CV |
| Tuned Random Forest | Randomized Search CV |
| Grid Search Best Model | Fine-tune the family selected by CV recall |

### ⚙️ Preprocessing & Optimization

The notebook delegates preprocessing to `prepare_data` in `src/risk_model.py`. Its comments specify KNN imputation and training-only fitting; the helper itself was not supplied, so its implementation, encoding and date handling cannot be verified.

Hyperparameter tuning uses three-fold stratified cross-validation and recall scoring. Randomized search evaluates three sampled configurations per tree family; grid search subsequently explores the selected family. Parameters include tree depth, split and leaf sizes, criterion, number of trees and feature selection, depending on the model.

## 📈 Evaluation Framework

| Metric | Interpretation |
|:--|:--|
| Accuracy | Overall proportion of correct predictions |
| Precision | Proportion of high-risk predictions that are actually high risk |
| Recall | Proportion of actual high-risk customers correctly identified |
| F1-score | Harmonic mean of precision and recall |
| ROC-AUC | Ability to distinguish the two classes across thresholds |

### 🚨 Confusion Matrix & Business Impact

| Actual / Predicted | Low risk | High risk |
|:--|:--|:--|
| Low risk | True Negative | False Positive (Type I) |
| High risk | False Negative (Type II) | True Positive |

False negatives may leave risky accounts undetected. False positives may trigger unnecessary review of low-risk customers. The notebook ranks models by recall, then F1-score, then ROC-AUC.

### 🏆 Model Results

The supplied notebook has no saved execution outputs. Model scores, confusion matrix counts and the winning model are therefore pending execution; no performance values are claimed here.

The notebook is designed to produce a ROC curve comparison, classification reports, train/test accuracy comparisons and the following CSV files:

| Output | Description |
|:--|:--|
| `model_evaluation.csv` | Metrics for all ten model configurations |
| `imbalance_comparison.csv` | Baseline versus four sampling methods |
| `tuning_comparison.csv` | Tuned versus untuned tree models |

## 📚 Notebook Roadmap

| Section | Questions | Coverage |
|:--|:--|:--|
| B | 7–9 | Dataset understanding, splitting and imputation |
| C | 10–12 | Baseline model, metrics and error analysis |
| D | 13–15 | Class imbalance and resampling |
| E | 16–19 | Tree models and overfitting analysis |
| F | 20–22 | Hyperparameter tuning |
| G | 23–25 | ROC analysis and model selection |
| H | 26–27 | Final report and evaluation exports |

## 🛠️ Technology Stack

<div align="center">
  <img src="https://skillicons.dev/icons?i=python,github,vscode" alt="Python, GitHub and VS Code" />
</div>

Python • Jupyter Notebook • Pandas • Matplotlib • Scikit-learn • Imbalanced-learn

## 📁 Project Structure

Recommended layout matching the notebook's relative paths:

```text
Risk-Alert-Classifier/
├── data/
│   └── credit_risk.csv                 # Supplied dataset
├── notebooks/
│   ├── Risk_Alert_Classifier.ipynb      # Supplied notebook
│   ├── model_evaluation.csv            # Generated after execution
│   ├── imbalance_comparison.csv        # Generated after execution
│   └── tuning_comparison.csv           # Generated after execution
├── src/
│   └── risk_model.py                   # Required dependency; not supplied
└── README.md
```

## 🚀 Getting Started

### 1️⃣ Install dependencies

```bash
python -m pip install pandas matplotlib scikit-learn imbalanced-learn notebook
```

### 2️⃣ Organize the project

Place the supplied CSV and notebook in the directories shown above. Obtain the original `src/risk_model.py` containing `prepare_data` before running the notebook.

### 3️⃣ Launch Jupyter Notebook

From the project root:

```bash
cd notebooks
python -m notebook
```

Open `Risk_Alert_Classifier.ipynb`, select the Python kernel and run all cells in order. Review the generated evaluation tables and plots.

## 🧩 Limitations & Future Enhancements

- Restore and verify the missing preprocessing helper and its feature transformations.
- Fit preprocessing inside each cross-validation fold using a pipeline to reduce validation leakage risk.
- Select models and thresholds on validation data, reserving an independent test set for final assessment; the current notebook ranks models on the test set.
- Evaluate precision-recall AUC, probability calibration and business-specific error costs.
- Audit fairness across demographic groups and validate on representative, time-separated data before any real-world credit use.
- Develop a Streamlit interface for interactive predictions (requested in Q27, but no app was supplied).
- Add dependency version pinning, automated tests and reproducible execution outputs.

## 💡 Conclusion

This project demonstrates an end-to-end approach to exploring imbalanced credit risk classification, from data preparation to model comparison and business-oriented evaluation. Final empirical conclusions depend on successful notebook execution and independent validation.

## 👨‍💻 Author

**Indrajeet Maheshwari**  
Computer Science | Data Analytics | Machine Learning

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/indrajeet-2005)

---

<div align="center">

### ⭐ If you find this project useful, consider starring the repository!

*Built for educational and portfolio purposes. Not a production credit decision system.*

</div>
