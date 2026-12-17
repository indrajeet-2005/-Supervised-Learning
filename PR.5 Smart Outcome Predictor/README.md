<div align="center">

# 🎓 Smart Outcome Predictor
### Ensemble Learning for Student Success & Educational Analytics

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-ML-189AB4?style=for-the-badge)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Streamlit Preview](https://img.shields.io/badge/Streamlit-Dashboard_Preview-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

**Predict course completion. Estimate final scores. Transform learning data into actionable insights.**

![Records](https://img.shields.io/badge/Student_Records-5%2C200-blue)
![Models](https://img.shields.io/badge/Model_Configurations-12-purple)
![Tasks](https://img.shields.io/badge/ML_Tasks-Classification_%26_Regression-success)

**Developed by Indrajeet Maheshwari**

[Overview](#-project-overview) • [Architecture](#-ml-architecture) • [Results](#-model-performance) • [Installation](#-getting-started) • [Author](#-author)

</div>

---

## 📌 Project Overview

Smart Outcome Predictor is an end-to-end machine learning notebook designed to analyze student engagement and academic performance in online learning environments. It benchmarks ensemble learning approaches against decision tree baselines across two supervised learning tasks:

- 🎯 **Binary classification:** Predict whether a student completes a course (`completion_status`).
- 📈 **Regression:** Estimate a student's final numerical score (`final_score`).

The project combines structured educational data, feature engineering, preprocessing pipelines, ensemble models and quantitative evaluation to explore how predictive analytics can support student success initiatives.

## 🚀 Project Highlights

| Indicator | Value |
|:--|--:|
| Student records | 5,200 |
| Original dataset columns | 19 |
| Engineered input features | 17 |
| Training records | 4,160 |
| Testing records | 1,040 |
| Classification configurations | 7 |
| Regression configurations | 5 |
| Missing values before preprocessing | 273 |
| Duplicate rows reported | 0 |

## 🖥️ Dashboard Preview

<div align="center">
<img src="app_dashboard_preview.webp" alt="Smart Outcome Predictor dashboard navigation illustration" width="100%" />
</div>

The supplied Streamlit dashboard illustration presents four intended sections: Overview, Model Evaluation, Prediction and Dataset (including CSV export). It is a navigation preview, not a live browser capture. The application source was not supplied with the notebook, so these interactive capabilities are not independently verified here.

## 🧰 Technology Stack

| Technology | Purpose |
|:--|:--|
| 🐍 Python | Core programming language |
| 🐼 Pandas | Data ingestion and transformation |
| 🔢 NumPy | Numerical operations and invalid-value handling |
| 🤖 Scikit-learn | Preprocessing, pipelines, ensemble learning and evaluation |
| ⚡ XGBoost | Gradient-boosted classification and regression |
| 📊 Matplotlib | Data and model-performance visualization |
| 📓 Jupyter Notebook | Reproducible experimentation |
| 📗 OpenPyXL | Excel dataset ingestion |

## 📂 Dataset & Feature Dictionary

Expected dataset: `Smart_Outcome_Predictor_Dataset_5200.xlsx`.

| Feature group | Original columns |
|:--|:--|
| Identifier | `student_id` |
| Student profile | `age`, `country_region`, `device_type`, `education_background` |
| Course information | `course_level`, `course_category`, `course_start_date`, `week_of_year` |
| Learning engagement | `sessions`, `time_spent_hours`, `videos_watched`, `quiz_attempts`, `assignments_submitted`, `forum_posts` |
| Academic indicators | `avg_quiz_score`, `attendance_rate` |
| Prediction targets | `completion_status`, `final_score` |

Missing values: `time_spent_hours` (112), `avg_quiz_score` (81), `attendance_rate` (80). Dataset provenance and licensing should be documented before redistribution.

## 🏗️ ML Architecture

```mermaid
flowchart TD
    A[Excel Dataset] --> B[Validation and Cleaning]
    B --> C[Feature Engineering]
    C --> D[Stratified 80-20 Split]
    D --> E[Preprocessing Pipelines]
    E --> F[Classification: 7 Models]
    E --> G[Regression: 5 Models]
    F --> H[F1 and ROC-AUC Evaluation]
    G --> I[RMSE and R2 Evaluation]
    H --> J[Exploratory Model Selection]
    I --> J
```

### ⚙️ Data Processing Pipeline

1. Validate required columns and clean column names.
2. Remove duplicate records and invalid or missing targets.
3. Exclude student identifiers and both target columns from model inputs.
4. Extract `start_month` and `start_year` from course start dates.
5. Encode completion labels as 0 (not completed) and 1 (completed).
6. Split data with `test_size=0.20`, `random_state=42` and classification stratification.
7. Apply median imputation and standard scaling to numerical features; constant imputation and one-hot encoding to categorical features, with unknown categories ignored.
8. Fit preprocessing within model pipelines, including stacking base estimators, to reduce preprocessing leakage.

Stacking uses three-fold stratified cross-validation for classification and three-fold K-fold cross-validation for regression. Logistic Regression and Ridge serve as the respective meta-estimators.

## 📊 Exploratory Data Analysis

### Course Completion Distribution
![Course completion distribution](completion_distribution.webp)

Approximately 62.5% of records represent non-completion and 37.5% represent completion, highlighting why accuracy alone is insufficient.

### Final Score Distribution
![Final score distribution](final_score_distribution.webp)

The supplied histogram shows a broad distribution, concentrated around the middle-to-upper score range, with a visible concentration near 100.

### Average Score by Course Category
![Average score by category](average_score_by_category.webp)

Design has the highest displayed average, while Data has the lowest. Differences are small; the chart does not establish statistical significance or causality.

## 🏆 Model Performance

Results below are from the saved notebook outputs, rounded to four decimal places. They are not newly reproduced runs.

### 🎯 Classification Benchmark

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|:--|--:|--:|--:|--:|--:|
| **Stacking** | 0.7442 | 0.6867 | **0.5846** | **0.6316** | **0.7946** |
| Hard Voting | **0.7462** | **0.6957** | 0.5744 | 0.6292 | — |
| XGBoost | 0.7394 | 0.6776 | 0.5821 | 0.6262 | 0.7856 |
| Soft Voting | 0.7375 | 0.6778 | 0.5718 | 0.6203 | 0.7939 |
| AdaBoost | 0.7356 | 0.6873 | 0.5410 | 0.6055 | 0.7834 |
| Bagging | 0.7019 | 0.6227 | 0.5205 | 0.5670 | 0.7619 |
| Decision Tree | 0.6308 | 0.5073 | 0.5359 | 0.5212 | 0.6118 |

**Selected classifier: Stacking** — highest F1 and ROC-AUC. Hard Voting achieves the highest accuracy, but does not expose probability scores for ROC-AUC in this implementation.

### 📈 Regression Benchmark

| Model | MAE ↓ | RMSE ↓ | R² ↑ |
|:--|--:|--:|--:|
| **XGBoost** | **8.1387** | **10.1096** | **0.4386** |
| Stacking | 8.1967 | 10.1914 | 0.4295 |
| Bagging | 8.2693 | 10.3233 | 0.4146 |
| AdaBoost | 8.5745 | 10.5312 | 0.3908 |
| Decision Tree | 11.3812 | 14.3847 | -0.1366 |

**Selected regressor: XGBoost** — lowest MAE and RMSE, and highest R². Its MAE corresponds to an average absolute error of approximately 8.14 score points.

## 💡 Key Findings & Potential Applications

- Ensemble approaches outperform the decision tree baselines on the selected evaluation metrics.
- Stacking offers the strongest observed F1 score for course completion; recall of approximately 58.5% leaves substantial room for improvement.
- XGBoost reduces RMSE by approximately 29.7% relative to the decision tree regressor.
- Potential applications include learning-support prioritization, course engagement analysis and academic performance monitoring, subject to validation.

## 📁 Suggested Repository Structure

```text
Smart-Outcome-Predictor/
├── README.md
├── Smart_Outcome_Predictor_Fixed(2).ipynb
├── Smart_Outcome_Predictor_Dataset_5200.xlsx
├── app_dashboard_preview.webp
├── average_score_by_category.webp
├── completion_distribution.webp
└── final_score_distribution.webp
```

The Excel dataset is required but was not included in the supplied files. Place it beside the notebook or in a `Dataset`, `dataset` or `data` folder, or configure `DATASET_PATH` in the notebook.

## 🚀 Getting Started

### 1. Create a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install pandas numpy matplotlib "scikit-learn>=1.2" xgboost openpyxl notebook
```

### 3. Add the Excel dataset and launch Jupyter

```bash
jupyter notebook
```

Open `Smart_Outcome_Predictor_Fixed(2).ipynb`, select the environment kernel and run all cells in order. Exact dependency versions were not provided; the command is a suggested setup, not a tested lockfile.

## 🛡️ Limitations & Responsible AI

- Models are ranked on the same holdout set used for evaluation. An independent test set or nested validation is required for an unbiased post-selection estimate.
- Engagement features must be available at the intended prediction time; otherwise temporal leakage may occur.
- Class imbalance, probability calibration, subgroup fairness and generalization require further evaluation.
- The regression R² of approximately 0.439 indicates considerable unexplained variation.
- Predictions should support human judgment, not determine student eligibility, grading or access to education automatically.

## 🔮 Future Roadmap

- [ ] Independent validation and hyperparameter optimization
- [ ] Confusion matrices, precision-recall curves and threshold optimization
- [ ] SHAP-based explainability and subgroup fairness evaluation
- [ ] Early-warning prediction using time-bounded engagement features
- [ ] Persist trained models and integrate a verified Streamlit application
- [ ] Add automated tests, dependency lockfile and deployment documentation

## 👨‍💻 Author

<div align="center">

### Indrajeet Maheshwari
**Data Analyst | Computer Science Student | Machine Learning Enthusiast**

[![GitHub](https://img.shields.io/badge/GitHub-indrajeet--2005-181717?style=for-the-badge&logo=github)](https://github.com/indrajeet-2005)

</div>

## 📜 License

No license was supplied. Add an appropriate license after confirming ownership and dataset redistribution rights.

---

<div align="center">

⭐ If you find this project useful, consider starring the repository.

**Built with Python, powered by data, focused on student success.**

</div>
