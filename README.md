Student Performance Analysis using Linear Regression

Project Overview

This project analyzes the relationship between student absences and academic performance (GPA) using **data visualization** and **machine learning**. The goal is to understand how attendance impacts student success and to predict GPA based on absence count.


Dataset Description

The dataset (`Student_performance_data _.csv`) contains student-related information, including:

* **Absences**: Number of classes missed by a student
* **GPA**: Grade Point Average (target variable)
* Other numerical and categorical features (used for correlation analysis)

 Data Insights

* A **correlation matrix** is computed to identify relationships between variables.
* The project focuses on **Absences vs GPA**, as they show a meaningful correlation.


 Project Steps

 1. Create / Use Dataset

A dataset containing student performance metrics is used. It includes attendance and GPA, which are key for this analysis.



2. Load and Explore Data

* The dataset is loaded using **Pandas**.
* A **correlation matrix** is computed to analyze relationships between numerical features.
* A **heatmap** is plotted to visualize correlations.



3. Feature Selection & Visualization

* Two features are selected based on correlation:

  * **Absences (input feature)**
  * **GPA (target variable)**
* A scatter plot is used to visualize their relationship.


4. Model Training

* A **Linear Regression model** (from `sklearn`) is used.
* The model is trained to learn the relationship between absences and GPA.



5. Results & Predictions

* The model outputs:

  * **Slope (coefficient)** → impact of absences on GPA
  * **Intercept** → baseline GPA
* Example prediction:

  * Predict GPA for a student with **5 absences**
* A regression line is plotted along with:

  * Actual data points
  * Predicted values

---

 Visualizations

The project includes:

Correlation heatmap
Scatter plot (Absences vs GPA)
Regression line with prediction point



Key Takeaways

* There is a **negative correlation** between absences and GPA (more absences → lower GPA).
* Linear regression provides a simple yet effective model for prediction.
* Visualization helps clearly understand trends in the data.



Technologies Used

* Python 
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn

