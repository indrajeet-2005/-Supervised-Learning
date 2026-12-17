<div align="center">

# 🧠 Message Intelligence System
### Machine Learning–Powered Spam Detection & Message Classification

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-14213D?style=for-the-badge)

![Records](https://img.shields.io/badge/Records-5%2C200-blue)
![Models](https://img.shields.io/badge/Models-4-orange)
![Features](https://img.shields.io/badge/Features-12-purple)
![Test Accuracy](https://img.shields.io/badge/Reported_Test_Accuracy-100%25-success)

**Transforming message characteristics into intelligent classification decisions.**

**Developed by Indrajeet Maheshwari**

[Overview](#-project-overview) • [Dataset](#-dataset-intelligence) • [Architecture](#-ml-workflow) • [Results](#-model-performance) • [Installation](#-getting-started) • [Author](#-author)

</div>

---

## 📌 Project Overview

The **Message Intelligence System** is a supervised machine learning project designed to distinguish legitimate messages from spam using structured message characteristics, keyword scores, sender behavior and temporal attributes. It implements a comparative classification workflow using four algorithms and evaluates them on a stratified held-out test set.

Rather than relying solely on message text, the notebook consumes 12 precomputed numerical features to investigate how multiple signals can support automated message classification.

> **Project scope:** An experimental Jupyter Notebook workflow, not a deployed messaging service or a raw-text inference API.

## 🎯 Objectives

- Explore message distributions, data types and missing values.
- Prepare numerical features without fitting preprocessing on the test set.
- Compare distance-based, margin-based and probabilistic classifiers.
- Evaluate accuracy, precision, recall, F1 score and confusion matrices.
- Establish a reproducible foundation for further spam detection research.

## 📊 Dataset Intelligence

| Metric | Value |
|:--|--:|
| Total records | 5,200 |
| Dataset columns | 16 |
| Model input features | 12 |
| Legitimate messages (0) | 4,227 (81.29%) |
| Spam messages (1) | 973 (18.71%) |
| Training records | 4,160 |
| Testing records | 1,040 |

<div align="center">
<img src="assets/dataset-overview.webp" alt="Dataset overview and class distribution" width="95%" />
</div>

The class distribution is imbalanced: a majority-class-only classifier would achieve approximately 81.29% accuracy across the full dataset. Consequently, precision, recall and F1 score provide important complementary evidence.

### 🧬 Feature Dictionary

| Feature | Description |
|:--|:--|
| `message_length` | Message length |
| `word_count` | Number of words |
| `num_urls` | URL count |
| `num_digits` | Digit count |
| `num_special_chars` | Special character count |
| `spam_keyword_score` | Precomputed spam keyword score |
| `legit_keyword_score` | Precomputed legitimate keyword score |
| `sender_activity_score` | Sender activity indicator |
| `sender_account_age_days` | Account age in days |
| `messages_sent_last_24h` | Recent sending volume |
| `hour_of_day` | Hour of message activity |
| `day_of_week` | Day-of-week indicator |

`spam_label` is the binary target. `message_id`, `message_text` and `timestamp` are not directly passed to the classifiers. The notebook does not implement raw-text feature extraction.

### 🧹 Data Quality & Preprocessing

| Column | Missing values |
|:--|--:|
| `sender_activity_score` | 106 |
| `sender_account_age_days` | 113 |
| `messages_sent_last_24h` | 162 |
| **Total missing cells** | **381** |

All other columns have zero missing values in the saved notebook output. Median imputation handles missing numerical values, followed by standardization using `StandardScaler`. Both transformers are fitted only on training data and then applied to test data.

## ⚙️ ML Workflow

```mermaid
flowchart TD
    A[Excel Dataset] --> B[Dataset Inspection]
    B --> C[Select 12 Features and Target]
    C --> D[Stratified 80-20 Split]
    D --> E[Median Imputation]
    E --> F[Standard Scaling]
    F --> G[KNN]
    F --> H[Linear SVM]
    F --> I[RBF SVM]
    F --> J[Gaussian Naive Bayes]
    G --> K[Evaluation]
    H --> K
    I --> K
    J --> K
    K --> L[Metrics and Confusion Matrices]
```

### 🔀 Train–Test Strategy

- Training: **80%** (4,160 records)
- Testing: **20%** (1,040 records)
- Random seed: `42`
- Stratification: `spam_label`

<div align="center">
<img src="assets/train-test-split.webp" alt="80-20 train test split" width="90%" />
</div>

## 🤖 Machine Learning Algorithms

| Algorithm | Configuration | Classification approach |
|:--|:--|:--|
| K-Nearest Neighbors | `n_neighbors=5` | Neighbor-based voting |
| Linear SVM | `kernel="linear"` | Linear maximum-margin boundary |
| RBF SVM | `kernel="rbf"` | Nonlinear kernel-based boundary |
| Gaussian Naive Bayes | `GaussianNB()` | Probabilistic classification |

### 🔍 KNN Parameter Exploration

| K | Test accuracy |
|--:|--:|
| 3 | 100.000% |
| 5 | 100.000% |
| 7 | 99.904% |
| 9 | 99.904% |
| 11 | 99.904% |
| 15 | 99.904% |

The final notebook uses K = 5. The parameter comparison uses the test set; a future revision should use training-only cross-validation for model selection to preserve an untouched final test set.

## 📈 Model Performance

Results below are taken from the saved notebook outputs, not an independent rerun.

| Model | Accuracy | Precision | Recall | F1 score |
|:--|--:|--:|--:|--:|
| KNN | 100% | 100% | 100% | 100% |
| Linear SVM | 100% | 100% | 100% | 100% |
| RBF SVM | 100% | 100% | 100% | 100% |
| Gaussian Naive Bayes | 100% | 100% | 100% | 100% |

<div align="center">
<img src="assets/model-comparison.webp" alt="Accuracy precision recall and F1 comparison across four classifiers" width="90%" />
</div>

Precision, recall and F1 are calculated with spam (1) as the positive class. All four models tie on the reported metrics; no unique best model is established.

### 🎯 Confusion Matrix — RBF SVM

<div align="center">
<img src="assets/confusion-matrix.webp" alt="RBF SVM confusion matrix" width="65%" />
</div>

| Actual / Predicted | Legitimate | Spam |
|:--|--:|--:|
| Legitimate | 845 (TN) | 0 (FP) |
| Spam | 0 (FN) | 195 (TP) |

All four classifiers report this same matrix on the 1,040-record test split. No false positives or false negatives were observed in that run.

### 🧮 Evaluation Metrics

- **Accuracy:** (TP + TN) / (TP + TN + FP + FN)
- **Precision:** TP / (TP + FP)
- **Recall:** TP / (TP + FN)
- **F1 score:** 2 × Precision × Recall / (Precision + Recall)

## 💡 Key Findings & Interpretation

- The supplied numerical features show strong class separability on the recorded split.
- Both simple and nonlinear classifiers achieve identical final scores.
- The Gaussian Naive Bayes example predicts class 0 for the first test record, matching its actual label.
- Perfect test scores warrant further investigation rather than a claim of universal accuracy.

> [!IMPORTANT]
> The reported 100% scores are specific to the saved experiment. Dataset provenance, duplicate-message overlap, keyword-score construction and potential target leakage have not been independently verified. External validation is necessary before real-world deployment.

## 🛠️ Technology Stack

| Technology | Purpose |
|:--|:--|
| Python | Core programming language |
| Pandas | Excel ingestion and data analysis |
| Scikit-learn | Preprocessing, classification and evaluation |
| Matplotlib | Performance visualization |
| Jupyter Notebook / IPython | Interactive experimentation |
| OpenPyXL | Excel reading dependency for setup |

## 📂 Suggested Repository Structure

```text
Message-Intelligence-System/
├── README.md
├── Message_Intelligence_System.ipynb
├── data/
│   └── Message_Intelligence_Dataset_5200.xlsx
└── assets/
    ├── dataset-overview.webp
    ├── train-test-split.webp
    ├── model-comparison.webp
    └── confusion-matrix.webp
```

## 🚀 Getting Started

### 1. Prerequisites

Install Python and open a terminal in the project directory. Place the original Excel dataset in `data/` using the exact filename shown above. The notebook also supports `../data/` as a fallback path.

### 2. Install dependencies

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

```bash
python -m pip install pandas matplotlib scikit-learn openpyxl notebook
```

### 3. Launch the notebook

```bash
jupyter notebook Message_Intelligence_System.ipynb
```

Run all cells in order to reproduce the workflow. Exact package versions and the original Excel dataset were not supplied with the documentation materials, so fresh-run equivalence is not guaranteed.

## 🌍 Potential Applications

- Email and SMS spam filtering
- Messaging-platform moderation support
- Suspicious sender behavior analysis
- Security analytics and classification research

These are potential applications, not integrations currently implemented in the notebook.

## 🔮 Future Roadmap

- [ ] Audit feature provenance, duplicates and target leakage.
- [ ] Add stratified cross-validation and training-only hyperparameter tuning.
- [ ] Evaluate independent and time-separated datasets.
- [ ] Add PR-AUC, ROC-AUC and threshold analysis.
- [ ] Package preprocessing and classifiers in a scikit-learn Pipeline.
- [ ] Implement reproducible raw-text feature extraction.
- [ ] Explore TF-IDF and other text classification baselines.
- [ ] Develop a Streamlit interface or REST API.
- [ ] Add model persistence, automated tests and drift monitoring.

## 🤝 Contributions

Suggestions, issue reports and improvements to evaluation methodology are welcome. Avoid committing private message content or sensitive sender information.

## 📄 License

No license was provided with the supplied project materials. Add an appropriate license after confirming dataset and code redistribution rights.

## 👨‍💻 Author

**Indrajeet Maheshwari**  
Data Analyst | Computer Science Student | Machine Learning Enthusiast

Focus areas: Python • Data Analytics • Machine Learning • Data Visualization

---

<div align="center">

### ⭐ If you find this project useful, consider starring the repository!

**Built with Python, curiosity and a data-driven mindset.**

Made with ❤️ by **Indrajeet Maheshwari**

</div>
