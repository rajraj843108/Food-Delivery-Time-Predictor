# 🍔 Food Delivery Time Predictor

\<p align="center">   \<b>Machine Learning | Python | Streamlit\</b> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python](https://img.shields.io/badge/Python-3.x-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/Machine-Learning-orange](https://img.shields.io/badge/Machine-Learning-orange)" />   \<img src="[https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)" />   \<img src="[https://img.shields.io/badge/Status-Completed-success](https://img.shields.io/badge/Status-Completed-success)" /> \</p>

## 📌 Project Overview

Food Delivery Time Predictor is a Machine Learning-based web application designed to estimate food delivery time based on various delivery-related factors.

This project uses **Linear Regression and Polynomial Regression** algorithms to predict delivery time. It also includes data preprocessing, Exploratory Data Analysis (EDA), and feature engineering to improve model performance.

An interactive **Streamlit Dashboard** allows users to enter delivery details and get predicted delivery time in minutes.

## 🎯 Project Objectives

- Predict estimated food delivery time using Machine Learning.
- Analyze different factors affecting delivery time.
- Implement and compare Linear and Polynomial Regression.
- Build an interactive and user-friendly web dashboard.
- Understand the complete Machine Learning workflow.

## 🛠️ Technologies Used

| Technology   | Purpose                     |
| ------------ | --------------------------- |
| Python       | Programming Language        |
| Pandas       | Data Manipulation           |
| NumPy        | Numerical Computing         |
| Matplotlib   | Data Visualization          |
| Seaborn      | Exploratory Data Analysis   |
| Scikit-learn | Machine Learning            |
| Streamlit    | Interactive Web Application |
| Pickle       | Model Serialization         |

## 🤖 Machine Learning Algorithms

### 1. Linear Regression

Used to predict delivery time by identifying a linear relationship between input features and the target variable.

### 2. Polynomial Regression

Used to capture non-linear relationships between delivery-related features and delivery time by introducing polynomial features.

**Target Variable:** `Delivery_Time_min`

## ⚙️ Project Workflow

1. Data Collection
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Model Training
6. Linear Regression Implementation
7. Polynomial Regression Implementation
8. Model Evaluation and Comparison
9. Model Saving using Pickle
10. Streamlit Dashboard Development

## ✨ Key Features

- 📊 Interactive data visualization.
- 🧹 Data preprocessing and cleaning.
- 🤖 Multiple regression models.
- 📈 Model performance comparison.
- ⏱️ Food delivery time prediction in minutes.
- 🌐 Interactive Streamlit web application.
- 💡 Simple and user-friendly interface.

## 📂 Project Structure

```text
Food-Delivery-Time-Predictor/
│
├── app.py
├── delivery_time_model.pkl
├── feature_columns.pkl
├── requirements.txt
│
├── dataset/
│   └── dataset.csv
│
├── notebooks/
│   └── model_training.ipynb
│
└── README.md
```

*Note: Adjust the folder and file names according to your actual repository structure.*

## 🚀 Installation & Setup

**Step 1: Clone the Repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Navigate to Project Directory**

```bash
cd Food-Delivery-Time-Predictor
```

**Step 3: Install Dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Run Streamlit Application**

```bash
streamlit run app.py
```

**Step 5: Open in Browser**

The Streamlit application will open in your browser, where you can enter delivery details and get predicted delivery time.

## 📊 Model Evaluation

Both Linear Regression and Polynomial Regression are implemented and compared to understand their prediction performance.

Evaluation metrics:

- R² Score
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)

## 🖥️ Application Preview

Add your Streamlit dashboard screenshots here.

```markdown
![Dashboard Preview](screenshots/dashboard.png)
```

## 🔮 Future Improvements

- Integrate advanced Machine Learning algorithms.
- Improve prediction accuracy through hyperparameter tuning.
- Deploy the application on Streamlit Community Cloud.
- Add real-time delivery tracking integration.

## 👨‍💻 Author

**Rishi Raj**

B.Tech – Computer Science & Engineering

GitHub: [Your GitHub Profile](https://github.com/rajraj843108)

LinkedIn: [Your LinkedIn Profile](https://www.linkedin.com/in/rishi-raj-843229246/)

---

\<p align="center">
&#x20; ⭐ If you find this project useful, consider giving it a star!
\</p>
