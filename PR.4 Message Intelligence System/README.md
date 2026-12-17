# 🧠 Message Intelligence System

> **An ML-powered message classification project that distinguishes legitimate messages from spam using message, keyword, sender-behaviour, and time-based features.**

<p align="center">
  <strong>👨‍💻 Author: Indrajeet Maheshwari</strong>
</p>

---

## 📌 Project Overview

The **Message Intelligence System** is a supervised machine learning project built to classify messages into two categories:

- 🟢 **Legitimate (0):** Normal, non-spam messages.
- 🔴 **Spam (1):** Messages identified as spam.

The project explores and compares four classification algorithms — **K-Nearest Neighbours (KNN), Linear Support Vector Machine (SVM), RBF SVM, and Gaussian Naive Bayes** — using a structured message dataset.

The workflow covers dataset inspection, missing-value handling, feature scaling, stratified train-test splitting, model training, evaluation, and confusion-matrix analysis.

## 🎯 Project Objectives

- Understand the structure and quality of a message-classification dataset.
- Explore useful message-content and sender-behaviour indicators.
- Prepare numerical features for machine learning.
- Train multiple classification models using a consistent split.
- Compare models with accuracy, precision, recall, and F1-score.
- Inspect classification errors through confusion matrices.

## 📊 Dataset at a Glance

The notebook loads an Excel dataset named **`Message_Intelligence_Dataset_5200.xlsx`**.

| Dataset statistic | Value |
|---|---:|
| Total records | **5,200** |
| Total columns | **16** |
| Legitimate messages (label `0`) | **4,227** |
| Spam messages (label `1`) | **973** |
| Training records | **4,160 (80%)** |
| Testing records | **1,040 (20%)** |

### Class distribution

- 🟢 Legitimate: 4,227 records (approximately **81.3%**)
- 🔴 Spam: 973 records (approximately **18.7%**)

The dataset is imbalanced toward legitimate messages, so the notebook evaluates precision, recall, and F1-score in addition to accuracy.

![Dataset overview](assets/dataset_overview.webp)

## 🧩 Features Used for Training

The notebook uses **12 numerical input features**:

| Feature | Description |
|---|---|
| `message_length` | Length of the message |
| `word_count` | Number of words in the message |
| `num_urls` | Number of URLs detected |
| `num_digits` | Number of digits |
| `num_special_chars` | Number of special characters |
| `spam_keyword_score` | Spam-keyword indicator score |
| `legit_keyword_score` | Legitimate-keyword indicator score |
| `sender_activity_score` | Sender activity score |
| `sender_account_age_days` | Sender account age in days |
| `messages_sent_last_24h` | Messages sent by the sender in the last 24 hours |
| `hour_of_day` | Hour associated with the message |
| `day_of_week` | Day-of-week value associated with the message |

**Target column:** `spam_label`

- `0` → Legitimate
- `1` → Spam

The dataset also contains `message_id`, `message_text`, and `timestamp`. These columns are not included in the notebook's model feature list.

## ⚙️ Tech Stack & Libraries

- 🐍 **Python**
- 📓 **Jupyter Notebook**
- 🧮 **Pandas** — data loading and manipulation
- 🔢 **Scikit-learn** — preprocessing, model training, and evaluation
- 📈 **Matplotlib** — visualisation
- 📄 **Excel (.xlsx)** — source dataset format

### Machine learning algorithms

1. **K-Nearest Neighbours (KNN)** — tested with multiple values of `k`; the final comparison uses `k = 5`.
2. **Linear SVM** — Support Vector Classifier with a linear kernel.
3. **RBF SVM** — Support Vector Classifier with an RBF kernel.
4. **Gaussian Naive Bayes** — probabilistic classification model.

## 🔬 Workflow

### 1. Load and inspect the data

The notebook reads the Excel file with Pandas and inspects the dataset dimensions, column information, missing values, and target-class distribution.

### 2. Select features and target

The 12 numerical features listed above are assigned to `X`, while `spam_label` is assigned to `y`.

### 3. Split the dataset

The notebook uses a reproducible, stratified 80:20 split:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
```

This produces **4,160 training records** and **1,040 testing records**.

![Train-test split](assets/train_test_split.webp)

### 4. Handle missing values

Three feature columns contain missing values in the inspected dataset:

- `sender_activity_score`: 106 missing values
- `sender_account_age_days`: 113 missing values
- `messages_sent_last_24h`: 162 missing values

The notebook uses `SimpleImputer(strategy="median")`. The imputer is fitted on the training data and then applied to the test data.

### 5. Scale numerical features

`StandardScaler` is fitted on the training data and used to transform both training and testing features. This keeps preprocessing learned from the training set.

### 6. Train and evaluate models

The notebook trains KNN, Linear SVM, RBF SVM, and Gaussian Naive Bayes, then compares their predictions using the same test split.

## 🏆 Model Performance

The saved notebook output reports the following scores:

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| KNN (`k=5`) | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Linear SVM | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| RBF SVM | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Gaussian Naive Bayes | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

<sub>Scores above reproduce the outputs saved in the supplied notebook; they are not an independent rerun.</sub>

![Model comparison](assets/model_comparison.webp)

### KNN parameter experiment

The notebook also evaluates KNN with several neighbour counts:

| K | Accuracy |
|---:|---:|
| 3 | 1.000000 |
| 5 | 1.000000 |
| 7 | 0.999038 |
| 9 | 0.999038 |
| 11 | 0.999038 |
| 15 | 0.999038 |

The final KNN model uses **K = 5**.

## 🧮 Confusion Matrix Analysis

The saved notebook reports the same confusion matrix for all four models:

| Actual class | Predicted Legitimate | Predicted Spam |
|---|---:|---:|
| Legitimate | **845** | **0** |
| Spam | **0** | **195** |

For the displayed RBF SVM matrix:

- ✅ True negatives (legitimate correctly classified): **845**
- ✅ True positives (spam correctly classified): **195**
- ⚠️ False positives: **0**
- ⚠️ False negatives: **0**

![RBF SVM confusion matrix](assets/rbf_svm_confusion_matrix.webp)

## 📁 Project Structure

A suggested repository layout matching the notebook's relative dataset lookup is:

```text
Message-Intelligence-System/
│
├── data/
│   └── Message_Intelligence_Dataset_5200.xlsx
│
├── assets/
│   ├── dataset_overview.webp
│   ├── train_test_split.webp
│   ├── model_comparison.webp
│   └── rbf_svm_confusion_matrix.webp
│
├── Message_Intelligence_System.ipynb
└── README.md
```

Keep the Excel file in `data/` so the notebook's `data/...` path works when launched from the project root. The notebook also checks `../data/...` as a fallback.

## 🚀 Getting Started

### Prerequisites

Install Python and Jupyter Notebook, then install the libraries used by the notebook:

```bash
pip install pandas matplotlib scikit-learn openpyxl jupyter
```

### Setup

1. Clone or download this repository.
2. Place `Message_Intelligence_Dataset_5200.xlsx` inside the `data/` folder.
3. Open a terminal in the project root.
4. Launch Jupyter:

```bash
jupyter notebook
```

5. Open `Message_Intelligence_System.ipynb`.
6. Run the notebook cells from top to bottom.

> 📌 The dataset itself was not included with the uploaded notebook. You must add the Excel file separately before running the project.

## 💡 Key Takeaways

- The notebook demonstrates an end-to-end tabular classification workflow.
- Missing numerical values are handled with median imputation.
- Feature scaling is applied after the train-test split.
- Stratification preserves the class proportions across the two splits.
- Four machine learning algorithms are compared using multiple evaluation metrics.
- Confusion matrices are used to inspect class-wise predictions.

## ⚠️ Important Evaluation Note

All four models show **100% scores** in the saved notebook output. This is an unusually strong result and should be validated before presenting it as evidence of real-world performance.

Recommended next checks:

- 🔍 Check for duplicate or near-duplicate records across training and testing data.
- 🧪 Evaluate on a separate, genuinely unseen dataset.
- 🧱 Check whether any feature directly or indirectly reveals the target label (target leakage).
- 📅 If messages are time-dependent, consider a chronological holdout in addition to a random split.
- 🔁 Use cross-validation and inspect class-wise precision/recall on new data.

These are validation recommendations, not problems confirmed by the supplied notebook.

## 🔮 Future Improvements

- Add text-based features using TF-IDF or suitable text embeddings.
- Compare the current models with Logistic Regression, Decision Trees, Random Forest, and ensemble methods.
- Add cross-validation and hyperparameter tuning.
- Build a reusable prediction pipeline that includes preprocessing.
- Create a small web interface or API for message classification.
- Track false positives and false negatives on fresh data.
- Add model persistence and a reproducible inference script.

## 👨‍💻 Author

**Indrajeet Maheshwari**

*Machine Learning | Data Analysis | Python*

---

⭐ If you find this project useful, consider giving the repository a star!

📌 **Disclaimer:** This is an educational machine learning project. Predictions should be validated on representative real-world data before being used in production or for consequential decisions.
