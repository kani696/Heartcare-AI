# config.py
import os

BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
DATA_DIR   = os.path.join(BASE_DIR, "data")
MODELS_DIR = os.path.join(BASE_DIR, "models")

RANDOM_STATE = 42
TEST_SIZE    = 0.2
TARGET_COL   = "target"

RISK_LEVELS = {
    "LOW":    (0.0, 0.35),
    "MEDIUM": (0.35, 0.65),
    "HIGH":   (0.65, 1.0)
}

RISK_COLORS = {
    "LOW":    "#2ecc71",
    "MEDIUM": "#f39c12",
    "HIGH":   "#e74c3c"
}

MODEL_NAMES = [
    "KNN",
    "Naive Bayes",
    "Decision Tree",
    "Logistic Regression",
    "Random Forest"
]

FEATURE_COLS = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal"
]

THEME = {
    "primary":    "#e74c3c",
    "secondary":  "#2c3e50",
    "background": "#f8f9fa",
    "card":       "#ffffff",
    "text":       "#2c3e50"
}

print("✅ Config loaded successfully!")