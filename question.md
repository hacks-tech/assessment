# Shipment Delivery Time Prediction
**Virtusa_ML Assessment_Set 7 | Section 1/2 | Coding 1(1)**

## Project Question
You are given a dataset in the form of an Excel file named `shipment_data_raw.xlsx` containing 1000 records of shipment details from an e-commerce company. Your goal is to build a machine learning model to predict the **estimated delivery time (in days)** based on various features.

---

## Dataset Details
The dataset contains approximately 5% missing values randomly distributed across different columns except the target column.

| Column | Type | Description |
| :--- | :--- | :--- |
| **package_weight** | Numerical | Weight of the package in kilograms |
| **distance_km** | Numerical | Distance the package will be shipped (in km) |
| **shipment_mode** | Categorical | Mode of shipment (Air, Road, Rail) |
| **warehouse_location**| Categorical | Location (East, West, North, South) |
| **delivery_priority** | Categorical | Priority level for delivery (Low, Medium, High) |
| **estimated_delivery_days**| Numerical | **Target Variable:** Actual days taken for delivery |

---

## Tasks

### Data Preprocessing
* Fill missing values in numerical columns with the **mean** of the respective column.
* Fill missing values in categorical columns with the **most frequent** value in that column.
* Encode categorical features using **one-hot encoding**.
* Split the data into training and testing sets (**80% train, 20% test**).

### Model Training and Evaluation
* Train a **Ridge Regression** model on the preprocessed training data.
* Predict the delivery time for the test data.
* Evaluate the model using **Mean Absolute Error (MAE)** metric and print the MAE value.
* Save the fully preprocessed dataset (with missing values handled and encoded features) along with the target column to a new Excel file named `shipment_data_cleaned.xlsx`.

---

## Deliverables
Python code with two functions:
1. `preprocess_data(df, target_col)`: For all preprocessing steps.
2. `train_and_evaluate_model(X_train, X_test, y_train, y_test)`: For training and evaluation.

---

## Instructions for Implementation
* **Complete the function definitions** provided in the starter code.
* **Install Office Viewer extension** to view the excel value.
* **Make sure to save the code**, whenever necessary.
* **If the test cases are failing**, please run and check the below given terminal commands to find the error location:
  ```bash
  python3 main.py
  python3 -m pytest tests.py -v