
# PurposeMed Interview Preparation: Medication Adherence Analysis Simulation

## Overview
This project contains a comprehensive data analysis simulation prepared for the **PurposeMed** application. It serves as a demonstration of applying advanced data science techniques to solve core healthcare business problems: **Patient Retention & Medication Adherence**.

Given the sensitivity of proprietary clinical data, this analysis utilizes the **Telco Customer Churn** public dataset as a proxy. The core philosophy is **"Data Storytelling"**, mapping telecommunications metrics to clinical context to derive actionable insights for digital health platforms (e.g., HIV PrEP or ADHD management).

## Key Files
- **[Analysis.ipynb](./Analysis.ipynb)**: The main Jupyter Notebook containing the end-to-end analysis pipeline.

## Analytical Approach
The notebook follows a rigorous data science workflow:

1.  **Data Storytelling & Mapping**: Re-contextualizing "Customer Churn" as "Discontinuation of Care" and "Contract Type" as "Prescription Model".
2.  **Exploratory Data Analysis (EDA)**: Visualizing distributions of tenure, costs, and churn rates.
3.  **Advanced Modeling (XGBoost)**:
    -   Implementing **XGBoost Classifier** for high-performance risk prediction.
    -   Handling **Class Imbalance** using `scale_pos_weight`.
    -   **Hyperparameter Tuning** via `RandomizedSearchCV` to optimize model performance (AUC/Recall).
    -   **Cross-Validation** (5-Fold) to ensure generalization.
4.  **Model Interpretability (SHAP)**: Using SHAP (SHapley Additive exPlanations) values to explain *why* specific patients are flagged as high-risk, crucial for clinical decision support.
5.  **Statistical Hypothesis Testing**: Rigorously validating the **"3-Month Hump"** (the critical drop-off period) using **Chi-Square** and **t-tests**.

## Strategic Insights & Conclusions
The analysis successfully translated technical model outputs into specific clinical retention strategies:

### 1. Prescription Model Optimization (Contract Type)
*   **Finding**: "Month-to-month" contracts were identified by XGBoost and SHAP as the top driver of discontinuation.
*   **Recommendation**: Transition stable patients to **3-month auto-refills**. Reducing the frequency of decision points (renewals) minimizes friction and "decision fatigue," directly improving long-term adherence.

### 2. Proactive Clinical Intervention (Tech Support)
*   **Finding**: Lack of "Tech Support" engagement strongly correlated with higher churn risk.
*   **Recommendation**: Implement **Proactive Care Check-ins** (via SMS/Nurse outreach) specifically at Month 2. Engaging the "silent" patients who don't reach out proactively is critical to bridging the gap to the 3-month mark.

### 3. The "3-Month Hump" (Tenure Risks)
*   **Finding**: Statistical analysis confirmed that patients in months 1-3 are significantly more vulnerable than established patients.
*   **Recommendation**: Focus educational resources and onboarding support on the **First 90 Days**. This is the critical window for habit formation; surviving this period drastically improves Customer Lifetime Value (CLV) and health outcomes.

---
*This repository demonstrates not just coding ability, but the capacity to translate raw data into strategic business value for a digital health organization.*
