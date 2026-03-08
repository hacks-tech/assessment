# ==================================
# COMPLETE THE FUNCTIONS GIVEN BELOW
# ==================================

# YOU CAN ALSO IMPORT NECESSARY LIBRARIES HERE IF NEEDED

def preprocess_data(df, target_col='estimated_delivery_days'):
    """
    Preprocess the shipment data.

    Steps:
    - Separate features and target column.
    - Identify categorical and numerical columns.
    - Handle missing values:
        * Numeric columns: Fill with mean.
        * Categorical columns: Fill with most frequent value.
    - Scale numeric features using StandardScaler.
    - Encode categorical features using OneHotEncoder.
    - Return:
        X_clean  : Transformed feature matrix (sparse/dense array).
        y        : Target values.
        cleaned_df : Full cleaned DataFrame including transformed features and target, ready to save.
    """
    pass

def train_and_evaluate_model(X_train, X_test, y_train, y_test):
    """
    Train a Ridge regression model on training data
    Predict on test data and evaluate using Mean Absolute Error (MAE)
    Return the MAE score
    """
    pass

# ==================================
# DO NOT MODIFY/EDIT BELOW THIS LINE
# ==================================

# Main Function

def main():
    # I/O Data Path
    input_path = os.path.join(os.path.dirname(__file__), "shipment_data_raw.xlsx")
    output_path = os.path.join(os.path.dirname(__file__), "shipment_data_cleaned.xlsx")

    # Read Data
    df = pd.read_excel(input_path)

    # Preprocess the data
    X, y, cleaned_df = preprocess_data(df)

    # Split the data into train and test sets (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Save the cleaned data to Excel for reference
    cleaned_df.to_excel(output_path, index=False)

    # Train Ridge regression model and evaluate on test set
    mae = train_and_evaluate_model(X_train, X_test, y_train, y_test)
    print(f"Model Evaluation:\nMean Absolute Error (MAE): {mae:.4f}")

#---------------------------------Main Block------------------------------------------

import subprocess
import sys
import os

def auto_install():
    flag_file = ".installed.flag"
    if not os.path.exists(flag_file):
        print("[INFO] Installing packages from installation.txt...")
        requirements_path = os.path.join(os.path.dirname(__file__), "installation.txt")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--force-reinstall", "-r", requirements_path])
        with open(flag_file, "w") as f:
            f.write("done")
        print("[INFO] Restarting script to apply package updates...\n")
        os.execv(sys.executable, [sys.executable] + sys.argv)

auto_install()

import pandas as pd
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.pipeline import Pipeline

if __name__ == "__main__":
    main()