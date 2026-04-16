# test_setup.py
# PURPOSE: Verify all libraries are installed correctly

print("🔍 Checking all libraries...")

try:
    import streamlit
    print(f" Streamlit: {streamlit.__version__}")
except:
    print(" Streamlit - NOT installed")

try:
    import pandas
    print(f" Pandas: {pandas.__version__}")
except:
    print(" Pandas - NOT installed")

try:
    import numpy
    print(f" Numpy: {numpy.__version__}")
except:
    print(" Numpy - NOT installed")

try:
    import sklearn
    print(f" Scikit-learn: {sklearn.__version__}")
except:
    print(" Scikit-learn - NOT installed")

try:
    import matplotlib
    print(f" Matplotlib: {matplotlib.__version__}")
except:
    print(" Matplotlib - NOT installed")

try:
    import seaborn
    print(f" Seaborn: {seaborn.__version__}")
except:
    print(" Seaborn - NOT installed")

try:
    import plotly
    print(f" Plotly: {plotly.__version__}")
except:
    print(" Plotly - NOT installed")

print("\n Setup check complete!")
