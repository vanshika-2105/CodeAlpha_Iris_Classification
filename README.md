# 🌸 Iris Flower Classification

A Machine Learning project developed as part of the **CodeAlpha Data Science Virtual Internship**.

This project predicts the species of an Iris flower using its sepal and petal measurements through supervised machine learning algorithms.

## 📌 Problem Statement

The objective is to develop a machine learning model that can accurately classify Iris flowers into three species:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

The classification is based on four input features: sepal length, sepal width, petal length, and petal width.

## 🎯 Project Objectives

- Explore and understand the Iris dataset.
- Perform exploratory data analysis (EDA).
- Clean and preprocess the dataset.
- Analyze feature relationships and importance.
- Train multiple machine learning models.
- Evaluate and compare model performance.
- Save the best-performing trained model.
- Develop an interactive prediction application using Streamlit.

## 📊 Dataset Information

The Iris dataset contains:

| Attribute | Details |
|---|---|
| Total samples | 150 |
| Features | 4 |
| Target classes | 3 |
| Missing values | None in the original dataset |

### Input Features

1. Sepal Length (cm)
2. Sepal Width (cm)
3. Petal Length (cm)
4. Petal Width (cm)

### Target Classes

- Setosa
- Versicolor
- Virginica

## ⚙️ Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Google Colab
- Git and GitHub

## 🔍 Project Workflow

1. Dataset Exploration
2. Exploratory Data Analysis
3. Data Preprocessing
4. Feature Analysis
5. Machine Learning Model Training
6. Model Evaluation and Hyperparameter Tuning
7. Model Saving and Prediction
8. Streamlit Application Development
9. Final Documentation

## 🤖 Machine Learning Algorithms

The following algorithms were implemented and evaluated:

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Decision Tree Classifier
- Random Forest Classifier

Random Forest was selected as the final model after model evaluation and hyperparameter tuning.

## 📈 Model Performance

**Best model:** Tuned Random Forest Classifier

**Test accuracy:** 96.67%

The model was evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- Cross-validation

## 🌐 Interactive Web Application

A Streamlit application was developed to allow users to enter flower measurements and receive predictions.

### Application Features

- Four numerical input fields
- Iris species prediction
- Prediction confidence
- Class probability visualization
- Model information dashboard

### 📸 Application Preview

**Screenshot 1 – Prediction Dashboard**

![Iris Flower Classification Dashboard](images/iris_prediction_app.png)

**Screenshot 2 – Prediction Results**

![Iris Flower Classification Results](images/iris_prediction_app%20(2).png)

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/vanshika-2105/CodeAlpha_Iris_Classification.git
```

### 2. Navigate to the project directory

```bash
cd CodeAlpha_Iris_Classification
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
python -m streamlit run app/app.py
```

The application will open in your browser.

## 📁 Project Structure

```text
CodeAlpha_Iris_Classification/
│
├── app/
│   └── app.py
│
├── data/
│   ├── iris_model_comparison.csv
│   ├── iris_test_preprocessed.csv
│   └── iris_train_preprocessed.csv
│
├── models/
│   └── iris_random_forest_model.pkl
│
├── notebooks/
│   ├── 01_iris_dataset_exploration.ipynb
│   ├── 02_Iris_Exploratory_Data_Analysis.ipynb
│   ├── 03_Iris_Data_Preprocessing.ipynb
│   ├── 04_Iris_Feature_Analysis.ipynb
│   ├── 05_Iris_Machine_Learning_Models.ipynb
│   ├── 06_Iris_Model_Evaluation.ipynb
│   └── 07_Iris_Model_Saving_and_Prediction.ipynb
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 🎓 Internship Information

**Organization:** CodeAlpha

**Domain:** Data Science

**Project:** Iris Flower Classification

**Project Duration:** 10 Days

## 👩‍💻 Author

**Vanshika Prajapati**

GitHub: [Vanshika-2105](https://github.com/vanshika-2105)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Developed as part of the CodeAlpha Data Science Internship.**
