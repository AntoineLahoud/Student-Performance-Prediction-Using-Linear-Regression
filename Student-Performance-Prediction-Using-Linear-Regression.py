import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn.linear_model
import seaborn as sns

# Load your dataset
data = pd.read_csv("Student_performance_data _.csv")

# Compute correlation matrix (numeric columns only)
corr_matrix = data.corr(numeric_only=True)

# Print correlation matrix in terminal
print("Correlation Matrix:\n")
print(corr_matrix)

# Plot heatmap similar to your example
plt.figure(figsize=(8,6))
sns.heatmap(corr_matrix,
            annot=True,
            cmap="coolwarm",
            fmt=".2f")

plt.title("Correlation Matrix - Student Performance Dataset")
plt.show()


# Prepare the data
X = np.c_[data["Absences"]]   # Feature
y = np.c_[data["GPA"]]        # Target

# Visualize the data
plt.scatter(data["Absences"], data["GPA"])
plt.xlabel("Absences")
plt.ylabel("GPA")
plt.title("Absences vs GPA")
plt.show()

# Select a linear model
model = sklearn.linear_model.LinearRegression()

# Train the model
model.fit(X, y)

# Print model parameters
print("Slope (coefficient):", model.coef_[0][0])
print("Intercept:", model.intercept_[0])

# Make a prediction
X_new = [[5]]  # Example: student with 5 absences
prediction = model.predict(X_new)
print("Predicted GPA:", prediction )



# Make prediction for 5 absences
X_new = [[5]]
prediction = model.predict(X_new)

# Predict all values for regression line
y_pred = model.predict(X)

plt.figure()

# Scatter actual data
plt.scatter(X, y, label="Actual GPA")

# Plot regression line
plt.plot(X, y_pred, color='red', label="Regression Line")

# Plot prediction point (red X)
plt.scatter(5, prediction, color='red', marker='x', s=200, label="Predicted GPA (5 Absences)")

plt.xlabel("Absences")
plt.ylabel("GPA")
plt.title("Absences vs GPA with Prediction")
plt.legend()

plt.show()
