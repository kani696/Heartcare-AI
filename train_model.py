# train_model.py
# DATASET: Real Kaggle Heart Disease Dataset (heart.csv)
# RECORDS: 1025 patients, 14 features
# TARGET : 1 = Disease, 0 = No Disease

import pandas as pd
import numpy as np
import os
import pickle
import warnings
warnings.filterwarnings('ignore')

from sklearn.model_selection import train_test_split
from sklearn.preprocessing   import StandardScaler
from sklearn.neighbors       import KNeighborsClassifier
from sklearn.naive_bayes     import GaussianNB
from sklearn.tree            import DecisionTreeClassifier
from sklearn.linear_model    import LogisticRegression
from sklearn.ensemble        import RandomForestClassifier
from sklearn.metrics         import (accuracy_score, precision_score,
                                     recall_score, f1_score,
                                     confusion_matrix)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

print("=" * 65)
print("   HEART DISEASE PREDICTION — FULL ML TRAINING PIPELINE")
print("   Dataset: heart.csv (1025 real patients)")
print("=" * 65)

os.makedirs("data",   exist_ok=True)
os.makedirs("models", exist_ok=True)
os.makedirs("assets", exist_ok=True)

# ─────────────────────────────────────────────────────────────
# STEP A: LOAD REAL DATASET
# ─────────────────────────────────────────────────────────────
print("\n📥 STEP A: Loading Real Dataset...")

df = pd.read_csv("data/heart.csv")

print(f"  ✅ Dataset loaded: {df.shape}")
print(f"  Columns : {list(df.columns)}")
print(f"  Target  : {df['target'].value_counts().to_dict()}")
print(f"  Disease rate: {df['target'].mean()*100:.1f}%")
print(f"\n  Sample data:")
print(df.head(3).to_string())

# ─────────────────────────────────────────────────────────────
# STEP B: HANDLE MISSING VALUES
# ─────────────────────────────────────────────────────────────
print("\n🔧 STEP B: Checking Missing Values...")

missing = df.isnull().sum()
total_missing = missing.sum()

if total_missing == 0:
    print("  ✅ No missing values found! Dataset is clean.")
else:
    print(f"  ⚠️  Found {total_missing} missing values. Fixing...")
    for col in df.columns:
        if df[col].isnull().any():
            df[col].fillna(df[col].median(), inplace=True)
    print(f"  ✅ Missing values fixed!")

print(f"  Dataset shape: {df.shape}")

# ─────────────────────────────────────────────────────────────
# STEP C: FEATURE ENGINEERING
# ─────────────────────────────────────────────────────────────
print("\n⚙️  STEP C: Feature Engineering...")
print("  WHY: Raw features miss important patterns.")
print("       New features help Random Forest learn better.\n")

# C1: Age Group
# WHY: Different age ranges = different cardiac risk levels
df["age_group"] = pd.cut(
    df["age"],
    bins=[0, 40, 50, 60, 100],
    labels=[0, 1, 2, 3]
).astype(int)
print("  ✅ age_group        → 0:<40  1:40-50  2:50-60  3:60+")

# C2: Blood Pressure Category
# WHY: Clinical BP categories have different risk profiles
df["bp_category"] = pd.cut(
    df["trestbps"],
    bins=[0, 120, 130, 140, 300],
    labels=[0, 1, 2, 3]
).astype(int)
print("  ✅ bp_category      → 0:Normal  1:Elevated  2:High  3:Crisis")

# C3: Cholesterol Category
# WHY: Healthy/Borderline/High cholesterol = different risk
df["chol_category"] = pd.cut(
    df["chol"],
    bins=[0, 200, 240, 300, 600],
    labels=[0, 1, 2, 3]
).astype(int)
print("  ✅ chol_category    → 0:Healthy  1:Borderline  2:High  3:VeryHigh")

# C4: Heart Rate Category
# WHY: Low max HR = poor cardiovascular fitness = higher risk
df["hr_category"] = pd.cut(
    df["thalach"],
    bins=[0, 100, 130, 160, 250],
    labels=[0, 1, 2, 3]
).astype(int)
print("  ✅ hr_category      → 0:VeryLow  1:Low  2:Normal  3:High")

# C5: Cholesterol / Heart Rate Ratio
# WHY: Higher ratio = more cholesterol per unit of heart work = risk
df["chol_hr_ratio"] = (df["chol"] / (df["thalach"] + 1)).round(2)
print("  ✅ chol_hr_ratio    → chol / thalach (composite risk)")

# C6: ST Depression Severity
# WHY: oldpeak > 2 is clinically significant marker
df["st_severity"] = pd.cut(
    df["oldpeak"],
    bins=[-0.1, 0.5, 1.5, 2.5, 10],
    labels=[0, 1, 2, 3]
).astype(int)
print("  ✅ st_severity      → 0:None  1:Mild  2:Moderate  3:Severe")

# C7: Multi Risk Score
# WHY: Patients with multiple risk factors = exponentially higher risk
df["multi_risk"] = (
    (df["age"]      > 55).astype(int) +
    (df["trestbps"] > 140).astype(int) +
    (df["chol"]     > 240).astype(int) +
    (df["exang"]    == 1).astype(int)  +
    (df["ca"]       > 0).astype(int)
)
print("  ✅ multi_risk       → sum of 5 risk factors (0-5)")

# C8: Thal encoded properly (already numeric in your dataset)
print("  ✅ thal             → already numeric (no encoding needed)")

print(f"\n  Dataset shape after engineering : {df.shape}")
print(f"  Original features               : 13")
print(f"  New engineered features         : 7")
print(f"  Total features                  : 20")

# ─────────────────────────────────────────────────────────────
# STEP D: FEATURE SELECTION VIA CORRELATION
# ─────────────────────────────────────────────────────────────
print("\n🎯 STEP D: Feature Selection (Correlation Analysis)...")

FEATURE_COLS = [
    # Original 13 clinical features
    "age", "sex", "cp", "trestbps", "chol", "fbs",
    "restecg", "thalach", "exang", "oldpeak", "slope",
    "ca", "thal",
    # 7 Engineered features
    "age_group", "bp_category", "chol_category",
    "hr_category", "chol_hr_ratio", "st_severity", "multi_risk"
]

X = df[FEATURE_COLS]
y = df["target"]

# Correlation with target
corr = df[FEATURE_COLS + ["target"]].corr()["target"].drop("target")
corr_sorted = corr.abs().sort_values(ascending=False)

print("\n  Top 10 features by correlation with heart disease:")
print("  " + "-" * 42)
for i, (feat, val) in enumerate(corr_sorted.head(10).items()):
    bar = "█" * int(val * 30)
    print(f"  {i+1:2}. {feat:<18} {bar} {val:.3f}")

print(f"\n  ✅ Using all {len(FEATURE_COLS)} features for Random Forest")

# ─────────────────────────────────────────────────────────────
# STEP E: TRAIN-TEST SPLIT + SCALING
# ─────────────────────────────────────────────────────────────
print("\n✂️  STEP E: Train-Test Split & Feature Scaling...")

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

scaler     = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

print(f"  Total samples  : {len(df)}")
print(f"  Training set   : {X_train_sc.shape}  (80%)")
print(f"  Testing set    : {X_test_sc.shape}   (20%)")
print(f"  Train disease  : {y_train.sum()} cases")
print(f"  Test disease   : {y_test.sum()} cases")
print(f"  ✅ Split and scaling complete!")

# ─────────────────────────────────────────────────────────────
# STEP F: TRAIN ALL 5 MODELS
# ─────────────────────────────────────────────────────────────
print("\n🤖 STEP F: Training All 5 Models...")
print("-" * 50)

models = {
    "KNN": KNeighborsClassifier(
        n_neighbors=7,
        weights='distance',
        metric='euclidean'
    ),
    "Naive Bayes": GaussianNB(
        var_smoothing=1e-9
    ),
    "Decision Tree": DecisionTreeClassifier(
        max_depth=6,
        min_samples_split=10,
        min_samples_leaf=5,
        random_state=42
    ),
    "Logistic Regression": LogisticRegression(
        C=1.0,
        max_iter=1000,
        random_state=42
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        max_depth=8,
        min_samples_split=5,
        min_samples_leaf=2,
        max_features='sqrt',
        random_state=42,
        n_jobs=-1
    )
}

results        = {}
trained_models = {}
all_y_preds    = {}

for name, model in models.items():
    print(f"  → Training {name:<22}", end=" ")
    model.fit(X_train_sc, y_train)
    y_pred = model.predict(X_test_sc)

    acc  = accuracy_score (y_test, y_pred)
    prec = precision_score(y_test, y_pred, zero_division=0)
    rec  = recall_score   (y_test, y_pred, zero_division=0)
    f1   = f1_score       (y_test, y_pred, zero_division=0)
    cm   = confusion_matrix(y_test, y_pred)

    results[name] = {
        "Accuracy":  round(acc  * 100, 2),
        "Precision": round(prec * 100, 2),
        "Recall":    round(rec  * 100, 2),
        "F1-Score":  round(f1   * 100, 2),
        "CM":        cm.tolist()
    }
    trained_models[name] = model
    all_y_preds[name]    = y_pred
    print(f"Acc={acc*100:.1f}%  "
          f"Prec={prec*100:.1f}%  "
          f"Rec={rec*100:.1f}%  "
          f"F1={f1*100:.1f}% ✅")

# ─────────────────────────────────────────────────────────────
# STEP G: RESULTS TABLE
# ─────────────────────────────────────────────────────────────
print("\n📊 STEP G: Model Comparison Table")
print("=" * 72)
print(f"{'Model':<24} {'Accuracy':>10} {'Precision':>10} "
      f"{'Recall':>8} {'F1-Score':>10}")
print("-" * 72)

for name, m in results.items():
    marker = "  🏆 SELECTED" if name == "Random Forest" else ""
    print(f"{name:<24} {m['Accuracy']:>9}%"
          f" {m['Precision']:>9}%"
          f" {m['Recall']:>7}%"
          f" {m['F1-Score']:>9}%{marker}")

print("=" * 72)
rf = results['Random Forest']
print(f"""
🏆 SELECTED MODEL : Random Forest
   Accuracy       : {rf['Accuracy']}%
   Precision      : {rf['Precision']}%
   Recall         : {rf['Recall']}%
   F1-Score       : {rf['F1-Score']}%

💡 WHY Random Forest?
   ✔ 200 trees combined = lower prediction error
   ✔ Handles non-linear patterns in clinical data
   ✔ Best suited for tabular medical datasets
   ✔ Provides feature importance rankings
   ✔ Robust against outliers in patient data
""")

# ─────────────────────────────────────────────────────────────
# STEP H: VISUALIZATIONS
# ─────────────────────────────────────────────────────────────
print("📈 STEP H: Creating Visualizations...")

# H1: Model Comparison
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle("Heart Disease Prediction — Model Performance Comparison",
             fontsize=14, fontweight='bold')

model_names  = list(results.keys())
metrics_list = ["Accuracy", "Precision", "Recall", "F1-Score"]
x      = np.arange(len(model_names))
width  = 0.2
colors = ["#3498db", "#2ecc71", "#f39c12", "#e74c3c"]

ax1 = axes[0]
for i, metric in enumerate(metrics_list):
    vals = [results[m][metric] for m in model_names]
    bars = ax1.bar(x + i * width, vals, width,
                   label=metric, color=colors[i],
                   alpha=0.85, edgecolor='white')
    for bar, val in zip(bars, vals):
        ax1.text(bar.get_x() + bar.get_width()/2,
                 bar.get_height() + 0.3,
                 f"{val:.0f}", ha='center', va='bottom',
                 fontsize=6.5, fontweight='bold')

ax1.set_xlabel("Models", fontsize=11)
ax1.set_ylabel("Score (%)", fontsize=11)
ax1.set_title("All Metrics Comparison", fontsize=12, fontweight='bold')
ax1.set_xticks(x + width * 1.5)
ax1.set_xticklabels(model_names, rotation=20, ha='right', fontsize=9)
ax1.legend(fontsize=9)
ax1.set_ylim(0, 115)
ax1.grid(axis='y', alpha=0.3)

ax2 = axes[1]
f1_vals    = [results[m]["F1-Score"] for m in model_names]
bar_colors = ["#e74c3c" if m == "Random Forest"
              else "#95a5a6" for m in model_names]
bars = ax2.bar(model_names, f1_vals,
               color=bar_colors, edgecolor='white', linewidth=1.5)
for bar, val in zip(bars, f1_vals):
    ax2.text(bar.get_x() + bar.get_width()/2,
             bar.get_height() + 0.3,
             f"{val:.1f}%", ha='center', va='bottom',
             fontsize=10, fontweight='bold')
ax2.set_title("F1-Score — Random Forest Wins 🏆",
              fontsize=12, fontweight='bold')
ax2.set_xticklabels(model_names, rotation=20, ha='right', fontsize=9)
ax2.set_ylim(0, 115)
ax2.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig("assets/model_comparison.png", dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ Saved: assets/model_comparison.png")

# H2: Confusion Matrix
cm_rf = confusion_matrix(y_test, all_y_preds["Random Forest"])
fig, ax = plt.subplots(figsize=(7, 6))
sns.heatmap(cm_rf, annot=True, fmt='d', cmap='Reds',
            xticklabels=['No Disease', 'Disease'],
            yticklabels=['No Disease', 'Disease'],
            ax=ax, linewidths=2, linecolor='white',
            annot_kws={'size': 16, 'weight': 'bold'})
ax.set_title("Confusion Matrix — Random Forest 🏆",
             fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel("Predicted", fontsize=12)
ax.set_ylabel("Actual",    fontsize=12)
tn, fp, fn, tp = cm_rf.ravel()
ax.text(0.5, -0.12,
        f"True Negative={tn}  False Positive={fp}  "
        f"False Negative={fn}  True Positive={tp}",
        transform=ax.transAxes, ha='center',
        fontsize=9, color='gray')
plt.tight_layout()
plt.savefig("assets/confusion_matrix.png", dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ Saved: assets/confusion_matrix.png")

# H3: Feature Importance
rf_model    = trained_models["Random Forest"]
importances = rf_model.feature_importances_
feat_series = pd.Series(importances,
                        index=FEATURE_COLS).sort_values(ascending=True)

fig, ax = plt.subplots(figsize=(10, 8))
colors_fi = ["#e74c3c" if v >= feat_series.quantile(0.75) else
             "#f39c12" if v >= feat_series.quantile(0.50) else
             "#3498db" for v in feat_series.values]
feat_series.plot(kind='barh', ax=ax,
                 color=colors_fi, edgecolor='white')
ax.set_title("Feature Importance — Random Forest\n"
             "🔴 High Impact   🟠 Medium   🔵 Low",
             fontsize=12, fontweight='bold')
ax.set_xlabel("Importance Score", fontsize=11)
ax.grid(axis='x', alpha=0.3)
for i, val in enumerate(feat_series.values):
    ax.text(val + 0.001, i, f"{val:.3f}",
            va='center', fontsize=8)
plt.tight_layout()
plt.savefig("assets/feature_importance.png",
            dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ Saved: assets/feature_importance.png")

# H4: Data Distribution
fig, axes = plt.subplots(2, 3, figsize=(15, 8))
fig.suptitle("Real Patient Data — Feature Distributions",
             fontsize=14, fontweight='bold')

plots = [
    ("age",      "Age Distribution",           "#3498db"),
    ("chol",     "Cholesterol (mg/dl)",         "#e74c3c"),
    ("trestbps", "Resting Blood Pressure",      "#2ecc71"),
    ("thalach",  "Max Heart Rate Achieved",     "#f39c12"),
    ("oldpeak",  "ST Depression (oldpeak)",     "#9b59b6"),
    ("target",   "Disease vs No Disease",       "#e74c3c"),
]

for ax, (col, title, color) in zip(axes.flatten(), plots):
    if col == "target":
        vals   = df["target"].value_counts().sort_index()
        labels = ['No Disease\n(0)', 'Disease\n(1)']
        bars   = ax.bar(labels, vals.values,
                        color=["#2ecc71","#e74c3c"],
                        edgecolor='white', linewidth=2)
        for bar, v in zip(bars, vals.values):
            ax.text(bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 2,
                    str(v), ha='center',
                    fontweight='bold', fontsize=12)
    else:
        ax.hist(df[col], bins=25, color=color,
                alpha=0.8, edgecolor='white')
        ax.axvline(df[col].mean(), color='black',
                   linestyle='--', alpha=0.7,
                   label=f"Mean: {df[col].mean():.1f}")
        ax.legend(fontsize=8)
    ax.set_title(title, fontsize=10, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig("assets/data_distribution.png",
            dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ Saved: assets/data_distribution.png")

# ─────────────────────────────────────────────────────────────
# STEP I: SAVE ALL MODELS
# ─────────────────────────────────────────────────────────────
print("\n💾 STEP I: Saving All Models & Metadata...")

# Save all 5 models
model_files = {
    "KNN":                 "knn.pkl",
    "Naive Bayes":         "naive_bayes.pkl",
    "Decision Tree":       "decision_tree.pkl",
    "Logistic Regression": "logistic_regression.pkl",
    "Random Forest":       "random_forest.pkl"
}
for name, fname in model_files.items():
    with open(f"models/{fname}", "wb") as f:
        pickle.dump(trained_models[name], f)
    print(f"  ✅ models/{fname}")

# Save scaler
with open("models/scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)
print("  ✅ models/scaler.pkl")

# Save feature columns list
with open("models/feature_cols.pkl", "wb") as f:
    pickle.dump(FEATURE_COLS, f)
print("  ✅ models/feature_cols.pkl")

# Save all results
with open("models/results.pkl", "wb") as f:
    pickle.dump(results, f)
print("  ✅ models/results.pkl")

# Save best model name
with open("models/best_model_name.pkl", "wb") as f:
    pickle.dump("Random Forest", f)
print("  ✅ models/best_model_name.pkl")

# ─────────────────────────────────────────────────────────────
# FINAL SUMMARY
# ─────────────────────────────────────────────────────────────
print("\n" + "=" * 65)
print("   ✅  TRAINING PIPELINE COMPLETE!")
print("=" * 65)
print(f""")
  📁 Dataset    : data/heart.csv
  👥 Patients   : {len(df)} real records
  🔧 Features   : {len(FEATURE_COLS)} (13 original + 7 engineered)
  ✂️  Split      : 80% train / 20% test

  🏆 Random Forest Results:
     Accuracy   : {results['Random Forest']['Accuracy']}%
     Precision  : {results['Random Forest']['Precision']}%
     Recall     : {results['Random Forest']['Recall']}%
     F1-Score   : {results['Random Forest']['F1-Score']}%
""")
print("=" * 65)