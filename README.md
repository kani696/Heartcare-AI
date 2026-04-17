Heart Disease Prediction System
📌 Project Overview

The Heart Disease Prediction System is a machine learning-based web application that predicts whether a person is likely to have heart disease based on medical parameters.

This project uses a real-world dataset (Kaggle Heart Disease Dataset) and implements a complete pipeline including:

Data preprocessing
Model training
Prediction system
User interface
🎯 Objective

To build an intelligent system that:

Accepts patient medical inputs
Analyzes key health indicators
Predicts the presence of heart disease
Provides recommendations and guidance
🧠 Machine Learning Workflow
1. Data Collection
Dataset: heart.csv
Records: 1025 patients
Features: 14 attributes
2. Features Used
Feature	Description
age	Age of the patient
sex	Gender (1 = Male, 0 = Female)
cp	Chest pain type
trestbps	Resting blood pressure
chol	Cholesterol level
fbs	Fasting blood sugar
restecg	ECG results
thalach	Maximum heart rate
exang	Exercise-induced angina
oldpeak	ST depression
slope	ECG slope
ca	Number of major vessels
thal	Thalassemia result
target	Output (1 = Disease, 0 = No Disease)
3. Data Preprocessing
Handling missing values (none found)
Feature selection
Data normalization (if applied)
4. Model Training
Algorithm used: (mention your model, e.g., Logistic Regression / Random Forest)
Dataset split:
Training set
Testing set
5. Model Evaluation
Accuracy score
Confusion matrix
Performance validation
🏗️ Project Structure
HEART_DISEASE_PROJECT/
│
├── assets/                 # Images / UI assets
├── data/                   # Dataset (heart.csv)
├── models/                 # Saved ML model
│
├── pages/                  # UI pages
│   ├── 1_Input_Form.py
│   ├── 2_Results.py
│   ├── 3_Recommendations.py
│   ├── 4_Hospitals.py
│   ├── 5_Doctor.py
│   ├── 6_Diet.py
│   ├── 7_Chat.py
│
├── utils/                  # Backend logic
│   ├── predict.py
│   ├── preprocessing.py
│   ├── recommend.py
│   ├── hospitals.py
│
├── train_model.py          # Model training script
├── app.py                  # Main application
├── config.py               # Configuration file
├── requirements.txt        # Dependencies
└── README.md               # Project documentation
💻 Technologies Used
Programming
Python
Libraries
pandas
numpy
scikit-learn
pickle
Tools
VS Code
Git & GitHub
🚀 How to Run the Project
Step 1: Clone Repository
git clone https://github.com/your-username/heart-disease-project.git
cd heart-disease-project
Step 2: Install Dependencies
pip install -r requirements.txt
Step 3: Run Model Training
python train_model.py
Step 4: Run Application
python app.py
📊 Output

The system will:

Take user input (health parameters)
Predict:
✅ Heart Disease Present
❌ No Heart Disease
Provide:
Recommendations
Doctor suggestions
Diet plans
🌟 Key Features
Real-time prediction
User-friendly interface
Medical recommendations
Modular project structure
Uses real-world dataset
⚠️ Disclaimer

This system is for educational purposes only and should not be used as a replacement for professional medical diagnosis.

📌 Future Improvements
Real-time hospital API integration
Mobile application
More accurate datasets
