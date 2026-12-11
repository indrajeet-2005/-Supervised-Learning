<div align="center">

# 💳 Credit Card Fraud Detection
### 🛡️ Machine Learning · Financial Risk Analytics · Intelligent Fraud Classification

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
![XGBoost](https://img.shields.io/badge/XGBoost-Gradient_Boosting-189AB4?style=for-the-badge)
![Domain](https://img.shields.io/badge/Domain-FinTech-0D9488?style=for-the-badge)

![Dataset](https://img.shields.io/badge/Transactions-284%2C807-blue)
![PR AUC](https://img.shields.io/badge/Best_Average_Precision-91.72%25-success)
![F1](https://img.shields.io/badge/Tuned_XGBoost_F1-88.24%25-success)
![Status](https://img.shields.io/badge/Status-Executed_Notebook-brightgreen)

**Detecting suspicious transactions through data-driven intelligence, imbalance-aware learning and business-oriented evaluation.**

[Overview](#-project-overview) • [Dataset](#-dataset-overview) • [Workflow](#-machine-learning-workflow) • [Results](#-model-performance) • [Installation](#-getting-started)

</div>

---

## 🎯 Project Overview

Credit card fraud detection is a highly imbalanced binary classification problem. This project investigates how machine learning can identify fraudulent transactions while controlling false alarms and investigation costs.

The notebook implements an end-to-end experimental workflow covering exploratory data analysis, feature engineering, resampling, model training, hyperparameter optimization, decision threshold selection and model persistence.

## 🚀 Key Features

- 🔍 Exploratory data analysis and transaction distribution visualization
- ⚖️ Class weighting, SMOTE and random undersampling comparison
- 🧬 Logarithmic amount transformation and hour-based feature engineering
- 🤖 Logistic Regression, Random Forest and XGBoost classifiers
- 🎛️ RandomizedSearchCV hyperparameter optimization
- 📈 Precision–recall curves and average precision evaluation
- 🎯 Validation-based F1 and recall-oriented threshold selection
- 💰 INR-based financial cost–benefit simulation
- 💾 Joblib model serialization and prediction demonstration

## 📊 Dataset Overview

| 📌 Attribute | 📋 Value |
|---|---:|
| Total transactions | 284,807 |
| Legitimate transactions | 284,315 |
| Fraudulent transactions | 492 |
| Fraud prevalence | 0.1727% |
| Columns | 31 |
| Missing values | 0 |
| Stratified experimental sample | 50,000 |
| Fraud cases in sample | 86 |

| Feature | Description |
|---|---|
| `Time` | Elapsed transaction time |
| `V1`–`V28` | Anonymized numerical features |
| `Amount` | Transaction amount |
| `Class` | Target: 0 = legitimate, 1 = fraud |

> [!IMPORTANT]
> The full CSV contains 284,807 records, but model experiments use a stratified sample of 50,000 records. Reported metrics are not full-dataset test results.

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) | Programming |
| ![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white) | Data manipulation |
| ![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white) | Numerical operations |
| ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C) | Data visualization |
| ![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0) | Imported visualization library |
| ![sklearn](https://img.shields.io/badge/Scikit--Learn-F7931E?logo=scikitlearn&logoColor=white) | Preprocessing, models and evaluation |
| ![imblearn](https://img.shields.io/badge/Imbalanced--Learn-6A1B9A) | Resampling |
| ![XGBoost](https://img.shields.io/badge/XGBoost-189AB4) | Gradient boosted classification |
| ![Joblib](https://img.shields.io/badge/Joblib-555555) | Model persistence |

## 🔄 Machine Learning Workflow

```mermaid
flowchart TD
 A[Credit card CSV] --> B[EDA and stratified sampling]
 B --> C[Feature engineering]
 C --> D[Stratified fit / validation / test split]
 D --> E[Fit preprocessing on training data]
 E --> F[Original / SMOTE / undersampling]
 F --> G[Logistic Regression comparison]
 G --> H[Random Forest and XGBoost]
 H --> I[RandomizedSearchCV]
 I --> J[Validation threshold selection]
 J --> K[Test evaluation and cost simulation]
 K --> L[Save and reload model]
```

### 01 · 🔎 Exploratory Data Analysis

The notebook examines descriptive statistics, log-scale class frequencies, transaction amount and time distributions, correlations, class-wise amount summaries and fraud rates by elapsed-hour bucket.

Within the selected correlation analysis (`V1`–`V10`), the three strongest absolute correlations with the target were `V10` (0.230), `V7` (0.216) and `V3` (0.205). These are associations, not causal findings.

### 02 · 🧬 Feature Engineering

- `Amount_log = log1p(Amount)` reduces the influence of highly skewed amounts.
- `Hour = (Time % 86400) // 3600` derives a relative hour within a 24-hour cycle, not a verified local clock hour.
- `StandardScaler` scales the two engineered features; the anonymized features pass through unchanged.
- Original `Time`, `Amount` and target `Class` are excluded from model inputs.

### 03 · ⚖️ Handling Class Imbalance

| Strategy | Legitimate | Fraud |
|---|---:|---:|
| Original fitting data | 29,948 | 52 |
| SMOTE | 29,948 | 2,994 |
| Random undersampling | 520 | 52 |

The original-data Logistic Regression uses balanced class weights and achieved the highest validation average precision among the three Logistic Regression strategies (0.6426).

### 04 · 🤖 Model Development

| Split | Records | Fraud cases |
|---|---:|---:|
| Fit | 30,000 | 52 |
| Validation | 10,000 | 17 |
| Test | 10,000 | 17 |

The notebook uses stratification and random seed `42`. Resampling is restricted to fitting data. XGBoost uses `scale_pos_weight` to address imbalance.

### 05 · 🎛️ Hyperparameter Optimization

`RandomizedSearchCV` evaluates 15 parameter combinations using 3-fold cross-validation and `average_precision` scoring.

| Best parameter | Value |
|---|---:|
| `n_estimators` | 300 |
| `max_depth` | 4 |
| `learning_rate` | 0.1 |
| `subsample` | 0.8 |
| `colsample_bytree` | 0.8 |
| Best CV average precision | 0.83095 |

## 🏆 Model Performance

The following results are taken from the executed notebook's 10,000-record test set. The notebook labels average precision as PR-AUC; technically, average precision is not identical to trapezoidal PR-AUC.

| Model / operating point | Precision | Recall | F1 | Average precision |
|---|---:|---:|---:|---:|
| Logistic Regression | 8.42% | 94.12% | 15.46% | 73.32% |
| Random Forest | 84.62% | 64.71% | 73.33% | 77.03% |
| XGBoost baseline | 87.50% | 82.35% | 84.85% | 90.98% |
| **Tuned XGBoost (0.5)** | **88.24%** | **88.24%** | **88.24%** | **91.72%** |
| XGBoost validation F1 cutoff | 100.00% | 76.47% | 86.67% | 91.72% |
| XGBoost recall-oriented cutoff | 1.45% | 100.00% | 2.86% | 91.72% |

### 📈 Tuned XGBoost at threshold 0.5

```text
Average precision  ██████████████████░░  91.72%
Precision          ██████████████████░░  88.24%
Recall             ██████████████████░░  88.24%
F1-score           ██████████████████░░  88.24%
```

| Actual / Predicted | Legitimate | Fraud |
|---|---:|---:|
| Legitimate | 9,981 | 2 |
| Fraud | 2 | 15 |

The confusion matrix is derived from the recorded test counts and cost simulation. The tuned model detects 15 of 17 fraud cases at threshold 0.5.

## 🎯 Decision Threshold Strategy

| Operating point | Threshold | Interpretation |
|---|---:|---|
| Default | 0.5 | Balanced observed precision and recall |
| Validation F1 | 0.986707 | No false positives observed on this test set; 4 fraud cases missed |
| Validation recall target | 0.0000276745 | All 17 test fraud cases detected, with many false alarms |

The notebook selects the validation F1 cutoff as its pilot candidate. This is distinct from the default threshold, which has the highest observed test F1 among the listed operating points. Neither test result guarantees future performance.

## 💰 Business Impact & Cost–Benefit Analysis

The notebook simulates ₹4,500 saved per detected fraud, ₹4,500 lost per missed fraud and ₹150 investigation cost per flagged transaction.

| Threshold | Detected fraud | False alerts | Missed fraud | Net benefit |
|---|---:|---:|---:|---:|
| 0.1 | 15 | 3 | 2 | ₹64,800 |
| 0.2 | 15 | 3 | 2 | ₹64,800 |
| 0.3 | 15 | 2 | 2 | ₹64,950 |
| 0.5 | 15 | 2 | 2 | ₹64,950 |
| 0.986707 | 13 | 0 | 4 | ₹56,550 |

**Highest observed simulated net benefit: ₹64,950 per 10,000 test transactions**, tied at thresholds 0.3 and 0.5.

The notebook also extrapolates ₹2,82,750 per 50,000 transactions at the validation F1 cutoff. This is a linear projection, not realized revenue. Net benefit is defined as prevented loss minus investigation cost; missed fraud loss is reported separately.

## 📁 Project Structure

```text
Credit-Card-Fraud-Detection/
├── FraudDetection_Executed(2).ipynb  # Executed notebook
├── creditcard.csv                   # Rename supplied creditcard(1).csv
├── README.md                        # Project documentation
└── fraud_detection_model.pkl        # Generated when notebook is run
```

## ⚙️ Getting Started

### 1. Install dependencies

```bash
python -m pip install pandas numpy matplotlib seaborn scikit-learn imbalanced-learn xgboost joblib notebook
```

### 2. Prepare the dataset

Place the supplied CSV and notebook in the same directory. Rename `creditcard(1).csv` to `creditcard.csv`, because the notebook reads that exact filename.

### 3. Run the notebook

```bash
jupyter notebook
```

Open `FraudDetection_Executed(2).ipynb` and select **Restart Kernel and Run All Cells**. The supplied notebook already contains saved outputs. Package versions are not pinned, so rerun results may vary across environments.

## 💾 Model Persistence & Inference

The final preprocessing and XGBoost pipeline is saved using Joblib. The notebook stores the selected threshold as `optimal_threshold_` and demonstrates reloading the model for ten test records.

```python
import joblib

model = joblib.load('fraud_detection_model.pkl')
# X_test is the engineered feature DataFrame from the notebook.
probabilities = model.predict_proba(X_test.head(10))[:, 1]
predictions = (probabilities >= model.optimal_threshold_).astype(int)
```

The saved pipeline expects engineered inputs, not raw transaction records. Load only trusted Joblib files.

## 🛡️ Limitations & Responsible Use

- Only 17 fraudulent transactions are present in the test set; estimates have substantial uncertainty.
- Random stratified splits do not demonstrate future-period generalization.
- Financial assumptions are illustrative, not verified banking costs.
- The notebook compares multiple operating points on the test set; fresh independent evaluation is needed before deployment.
- This is an experimental analytics project, not a production banking system.

## 🔮 Future Enhancements

- [ ] Train and evaluate on a larger portion of the dataset
- [ ] Time-based validation and independent holdout testing
- [ ] SHAP-based model explainability
- [ ] Probability calibration and cost-based threshold optimization
- [ ] Streamlit dashboard or FastAPI inference service
- [ ] Model drift monitoring and human review workflow

## 👨‍💻 Author

**Indrajeet Maheshwari**  
Data Analytics · Machine Learning · Computer Science

[![GitHub](https://img.shields.io/badge/GitHub-indrajeet--2005-181717?style=for-the-badge&logo=github)](https://github.com/indrajeet-2005)

---

<div align="center">

### ⭐ Found this project useful? Consider starring the repository!

**Turning transaction data into actionable fraud-risk insights.**

</div>
