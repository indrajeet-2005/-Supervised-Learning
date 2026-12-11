<div align="center">

# 🏡 Robust Regression Engine
### House Price Prediction | Machine Learning & Predictive Analytics

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)

![Records](https://img.shields.io/badge/Records-3800-blue?style=flat-square)
![Models](https://img.shields.io/badge/Models-8-purple?style=flat-square)
![R2](https://img.shields.io/badge/Best_R%C2%B2-0.926982-success?style=flat-square)

**Turning property data into measurable price predictions through comparative regression modeling.**

</div>

---

## 📑 Table of Contents

- [Project overview](#-project-overview)
- [Dataset](#-dataset)
- [Technology stack](#-technology-stack)
- [Machine learning workflow](#-machine-learning-workflow)
- [Cross-validation](#-cross-validation)
- [Model performance](#-model-performance)
- [Key insights](#-key-insights)
- [Visualizations](#-visualizations)
- [Getting started](#-getting-started)
- [Model export](#-model-export)
- [Limitations and future scope](#-limitations-and-future-scope)
- [Author](#-author)

## 🎯 Project Overview

The **Robust Regression Engine** is an end-to-end machine learning notebook that estimates residential property prices in Indian rupees (INR). It compares regularized linear regression, tree-based learning, ensemble learning and support vector regression using a common held-out test set.

### 🚀 Objectives

- Explore the relationship between property characteristics and sale prices.
- Engineer date-based features and standardize numerical inputs where required.
- Compare eight regression configurations using four evaluation metrics.
- Examine regularization, hyperparameter selection and generalization.
- Compare four cross-validation strategies and export a trained Random Forest model.

## 📊 Dataset

**Source file:** `house_price_dataset.xlsx` (provided with the project; external provenance not specified).

| 📌 Attribute | Value |
|---|---:|
| Property records | 3,800 |
| Original columns | 12 |
| Missing values | 0 |
| Engineered model features | 11 |
| Training records | 3,040 (80%) |
| Testing records | 760 (20%) |
| Target | `house_price_inr` |

### 🗂️ Data Dictionary

| Column | Description |
|---|---|
| `property_id` | Property identifier; excluded from modeling |
| `sale_date` | Sale date; used to derive year and month |
| `area_sqft` | Property area in square feet |
| `bedrooms` | Number of bedrooms |
| `bathrooms` | Number of bathrooms |
| `location_score` | Location score |
| `property_age` | Property age |
| `distance_city_km` | Distance to city in kilometers |
| `near_school` | Binary school proximity indicator |
| `near_metro` | Binary metro proximity indicator |
| `crime_rate_index` | Crime rate index |
| `house_price_inr` | Target property price in INR |

## 🛠 Technology Stack

| Technology | Purpose |
|---|---|
| 🐍 Python | Programming and machine learning |
| 🐼 Pandas | Excel ingestion and data preparation |
| 🔢 NumPy | Numerical operations and RMSE |
| 📈 Matplotlib | Exploratory and model visualizations |
| 🤖 Scikit-learn | Preprocessing, training, validation and metrics |
| 📓 Jupyter Notebook | Interactive development and analysis |
| 📗 openpyxl | Reading Excel workbooks |
| 📦 Pickle | Model serialization |

## ⚙ Machine Learning Workflow

```mermaid
flowchart TD
    A[Excel Dataset] --> B[Data Inspection and EDA]
    B --> C[Date Feature Engineering]
    C --> D[80:20 Train-Test Split]
    D --> E[StandardScaler]
    D --> F[Tree-Based Models]
    E --> G[Ridge, Lasso and SVR]
    F --> H[Model Evaluation]
    G --> H
    C --> I[Cross-Validation Comparison]
    H --> J[Performance and Generalization Analysis]
    J --> K[Random Forest Model Export]
```

### 🔬 Preprocessing & Feature Engineering

- Inspect dimensions, data types and missing values.
- Convert `sale_date` to datetime and sort records chronologically.
- Extract `year` and `month`; remove identifier, raw date and target from predictors.
- Use a reproducible random split (`random_state=42`).
- Fit `StandardScaler` on training features and transform test features for Ridge, Lasso and SVR.
- Scale the SVR target to millions of INR during training and convert predictions back to INR.

### 🧠 Regression Algorithms

| Model | Configuration |
|---|---|
| Ridge | L2 regularization; selected alpha = 1 |
| Lasso | L1 regularization; selected alpha = 100 |
| Decision Tree | Unrestricted depth |
| Limited Tree | `max_depth=5`, `min_samples_leaf=5` |
| Random Forest | 100 estimators |
| Linear SVR | Linear kernel, C=10, epsilon=0.1 |
| RBF SVR | RBF kernel, C=10, gamma=scale, epsilon=0.1 |
| Tuned RBF SVR | RBF kernel, C=100, gamma=scale, epsilon=0.05 |

RidgeCV and LassoCV test alpha values of 0.1, 1, 10 and 100 using five-fold cross-validation.

## 🔄 Cross-Validation

A separate Decision Tree regressor (`max_depth=6`, `min_samples_leaf=5`) is evaluated using the following strategies. Stratified folds use five quantile-based price groups.

| Validation strategy | Mean MSE (INR²) |
|---|---:|
| K-Fold (5 folds) | 7.914624 × 10¹² |
| Stratified K-Fold (5 folds) | 7.823969 × 10¹² |
| Leave-One-Out (3,800 folds) | **7.530535 × 10¹²** |
| Time Series Split (5 folds) | 8.244834 × 10¹² |

LOOCV produces the lowest mean MSE in this experiment, although it is computationally expensive. Time Series Split preserves chronological order and addresses a different evaluation scenario.

## 🏆 Model Performance

Results below are taken from the saved notebook outputs, ranked by test R². Error values are rounded.

| Model | MSE (INR²) | MAE (₹ lakh) | RMSE (₹ lakh) | R² |
|---|---:|---:|---:|---:|
| 🥇 **RBF SVR** | **5.605601 × 10¹²** | **17.61** | **23.68** | **0.926982** |
| 🥈 Random Forest | 5.612883 × 10¹² | 17.65 | 23.69 | 0.926887 |
| 🥉 Ridge | 6.507087 × 10¹² | 19.56 | 25.51 | 0.915239 |
| Lasso | 6.507467 × 10¹² | 19.57 | 25.51 | 0.915234 |
| Linear SVR | 6.602212 × 10¹² | 19.40 | 25.69 | 0.914000 |
| Tuned RBF SVR | 6.997388 × 10¹² | 20.00 | 26.45 | 0.908852 |
| Limited Tree | 9.298332 × 10¹² | 23.46 | 30.49 | 0.878880 |
| Decision Tree | 9.915367 × 10¹² | 23.74 | 31.49 | 0.870843 |

> 🏅 **Best observed model: RBF SVR.** It explains approximately 92.70% of the variation in held-out house prices. R² is not classification accuracy; its mean absolute prediction error is approximately ₹17.61 lakh.

### 📐 Evaluation Metrics

- **MSE:** Mean squared prediction error; penalizes large errors.
- **MAE:** Mean absolute prediction error in INR.
- **RMSE:** Square root of MSE, expressed in INR.
- **R²:** Proportion of target variation explained relative to a mean baseline.

## 💡 Key Insights

- RBF SVR narrowly outperforms Random Forest on the held-out test set.
- Area and location score have the largest absolute standardized coefficients in Ridge and Lasso.
- Increasing RBF SVR's C and reducing epsilon did not improve test performance in the tested configuration.
- The unrestricted Decision Tree shows a substantial train-test gap, consistent with overfitting.

| Model | Train R² | Test R² |
|---|---:|---:|
| Decision Tree | 1.0000 | 0.8708 |
| Random Forest | 0.9894 | 0.9269 |
| Ridge | 0.9187 | 0.9152 |

## 📉 Visualizations

The following six original project screenshots illustrate the analysis and model evaluation:

1. 🏘️ House price distribution histogram
2. 📏 Property area versus house price scatter plot
3. 📊 Ridge versus Lasso coefficient comparison
4. 🔄 Cross-validation MSE comparison
5. 🌳 Random Forest feature importance
6. 🎯 RBF SVR actual versus predicted prices


### 🏘️ House Price Distribution

![🏘️ House Price Distribution](assets/price-distribution.png)

> **Insight:** The histogram shows a right-skewed distribution of property prices.

### 📏 Area vs. House Price

![📏 Area vs. House Price](assets/area-vs-price.png)

> **Insight:** Larger properties generally have higher prices, with greater variation at larger areas.

### 📊 Ridge & Lasso Coefficients

![📊 Ridge & Lasso Coefficients](assets/coefficients.png)

> **Insight:** Area and location score have the largest positive coefficients in this comparison.

### 🔄 Cross-Validation Comparison

![🔄 Cross-Validation Comparison](assets/cross-validation.png)

> **Insight:** LOOCV has the lowest displayed MSE among the four validation methods.

### 🌳 Random Forest Feature Importance

![🌳 Random Forest Feature Importance](assets/feature-importance.png)

> **Insight:** Property area and location score dominate the model’s feature importance.

### 🎯 RBF SVR — Actual vs. Predicted Prices

![🎯 RBF SVR — Actual vs. Predicted Prices](assets/actual-vs-predicted.png)

> **Insight:** Predictions broadly follow actual prices, with some dispersion at higher values.

## 🚀 Getting Started

### 📁 Recommended Repository Structure

```text
House-Price-Prediction/
├── Dataset/
│   └── house_price_dataset.xlsx
├── assets/                      # Notebook charts
├── PR.2.ipynb                   # Main analysis notebook
├── README.md
└── house_price_model.pkl        # Generated when notebook runs
```

### 1️⃣ Install Dependencies

```bash
python -m pip install pandas numpy matplotlib scikit-learn openpyxl jupyter
```

### 2️⃣ Prepare the Dataset

Place `house_price_dataset.xlsx` inside the `Dataset` directory, matching the notebook's existing relative path.

### 3️⃣ Launch the Notebook

```bash
jupyter notebook PR.2.ipynb
```

Run all cells in order. Leave-One-Out cross-validation may take considerably longer than the other steps.

## 📦 Model Export

The final notebook cell serializes the trained **Random Forest**, not the highest-scoring RBF SVR, for intended Streamlit integration.

```python
import pickle

with open("house_price_model.pkl", "wb") as file:
    pickle.dump(forest, file)
```

The exported forest expects the 11 engineered features in their training order, without standardization. Only load pickle files from trusted sources. A Streamlit application is not included in the supplied files.

## 🔮 Limitations and Future Scope

- Fit scaling inside cross-validation pipelines to prevent fold-level preprocessing leakage during alpha selection.
- Use chronological holdout evaluation for future-price forecasting; the current main test split is random.
- Use a separate final holdout or nested cross-validation for unbiased model selection.
- Validate performance on independent property data and document dataset provenance.
- Explore additional hyperparameter tuning, residual analysis and prediction intervals.
- Develop a Streamlit interface with input validation and consistent feature engineering.
- Pin dependency versions and export the full preprocessing/model pipeline for deployment.

## 👨‍💻 Author

**Indrajeet Maheshwari**  
Computer Science | Data Analytics | Machine Learning

## ⭐ Support

If you find this project useful, consider starring the repository and sharing constructive feedback.

---

<div align="center">

**🏡 Data → Insights → Models → Predictions**

Made with Python, curiosity and a passion for data science.

</div>
