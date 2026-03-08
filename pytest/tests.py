import os
import pandas as pd
import ast

def test_cleaned_data_exists_and_no_missing():
    assert os.path.exists("shipment_data_cleaned.xlsx"), "shipment_data_cleaned.xlsx is missing."

    df = pd.read_excel("shipment_data_cleaned.xlsx")
    assert not df.isnull().values.any(), "Cleaned data contains missing values."
    assert not df.isnull().all(axis=0).any(), "There is an entirely empty column in the cleaned data."

def test_ridge_model_created():
    with open("main.py", "r") as f:
        tree = ast.parse(f.read())

    class RidgeVisitor(ast.NodeVisitor):
        def __init__(self):
            self.found = False

        def visit_Call(self, node):
            if isinstance(node.func, ast.Name) and node.func.id == "Ridge":
                self.found = True
            self.generic_visit(node)

    visitor = RidgeVisitor()
    visitor.visit(tree)
    assert visitor.found, "Ridge model is not created in main.py"

def test_required_function_calls_present():
    with open("main.py", "r") as f:
        tree = ast.parse(f.read())

    required_calls = {"Ridge", "fit", "predict", "mean_absolute_error"}
    used_calls = set()

    class FunctionCallVisitor(ast.NodeVisitor):
        def visit_Call(self, node):
            if isinstance(node.func, ast.Name):
                used_calls.add(node.func.id)
            elif isinstance(node.func, ast.Attribute):
                used_calls.add(node.func.attr)
            self.generic_visit(node)

    FunctionCallVisitor().visit(tree)

    for call in required_calls:
        assert call in used_calls, f"Function call '{call}' not found in main.py"

def test_cleaned_data_column_integrity():
    df = pd.read_excel("shipment_data_cleaned.xlsx")
    assert "estimated_delivery_days" in df.columns, "Target column 'estimated_delivery_days' missing in cleaned data."
    assert df.shape[0] > 0, "Cleaned data file is empty."