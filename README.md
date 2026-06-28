# 🎓 Student Placement Predictor

A complete End-to-End Machine Learning web application built using **Python**, **Logistic Regression**, and **Streamlit**. The model predicts whether a student will get placed based on their CGPA and IQ scores.

## 🚀 Features
- **Exploratory Data Analysis (EDA):** Performed on Google Colab using Pandas, NumPy, and Matplotlib.
- **Feature Scaling:** Applied standard scaling (`StandardScaler`) to normalize feature values.
- **Model Training:** Binary classification using Scikit-Learn's `LogisticRegression`.
- **Interactive Web UI:** Built with Streamlit for clean and instant live user predictions.

## 📁 File Structure
- `app.py`: Main backend and UI file for the Streamlit web application.
- `model.pkl`: The trained Logistic Regression model saved via pickle.
- `scaler.pkl`: The fitted scaling parameters to ensure identical preprocessing of user input data.
- `placement_predictor.ipynb`: The primary Google Colab research notebook containing complete code and decision boundary visualizations.
