# AI-POWERED-CUSTOMER-RETENTION-SYSTEM

<h1 align="center">AI-Powered Customer Retention Prediction System</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Machine%20Learning-Customer%20Churn-blue?style=for-the-badge">
  <img src="https://img.shields.io/badge/Flask-Web%20Application-green?style=for-the-badge">
  <img src="https://img.shields.io/badge/Model-Logistic%20Regression-orange?style=for-the-badge">
</p>

<hr>

<h2>📌 ABSTRACT</h2>

<p>
Customer retention is important for maintaining business growth and profitability, especially in competitive industries like telecommunications, banking, and e-commerce. Customer churn happens when users stop using a company’s services, which leads to revenue loss and higher costs to gain new customers.
</p>

<p>
This project presents an <b>AI-Powered Customer Retention Prediction System</b> developed using advanced machine learning techniques to identify customers who are likely to churn. The system follows a structured end-to-end pipeline that includes:
</p>

<ul>
<li>Data Cleaning</li>
<li>Handling Missing Values</li>
<li>Variable Transformation</li>
<li>Outlier Handling</li>
<li>Categorical Encoding</li>
<li>Data Balancing</li>
<li>Feature Scaling</li>
<li>Hyperparameter Tuning</li>
<li>Exploratory Data Analysis (EDA)</li>
</ul>

<p>
Multiple machine learning algorithms were implemented and evaluated including:
</p>

<ul>
<li>K-Nearest Neighbors (KNN)</li>
<li>Naïve Bayes</li>
<li>Decision Tree</li>
<li>Logistic Regression</li>
<li>AdaBoost</li>
<li>Gradient Boosting</li>
<li>XGBoost</li>
</ul>

<p>
The final optimized model was deployed using a Flask-based web application that provides real-time churn prediction.
</p>

<hr>

<h2>📊 DATASET OVERVIEW</h2>

<table border="1" cellpadding="10">
<tr>
<th>Attribute</th>
<th>Details</th>
</tr>

<tr>
<td>Total Records</td>
<td>7043 Customers</td>
</tr>

<tr>
<td>Total Features</td>
<td>21 Features</td>
</tr>

<tr>
<td>Target Variable</td>
<td>Churn (Yes / No)</td>
</tr>
</table>

<hr>

<h2>🧠 MACHINE LEARNING ALGORITHMS USED</h2>

<ul>
<li>K-Nearest Neighbors (KNN)</li>
<li>Naïve Bayes</li>
<li>Decision Tree</li>
<li>Logistic Regression</li>
<li>Random Forest</li>
<li>AdaBoost</li>
<li>Gradient Boosting</li>
<li>XGBoost</li>
<li>Support Vector Machine (SVM)</li>
</ul>

<hr>

<h2>⚙️ TECHNOLOGIES USED</h2>

<h3>Programming Language</h3>

<ul>
<li>Python</li>
</ul>

<h3>Libraries</h3>

<ul>
<li>NumPy</li>
<li>Pandas</li>
<li>Scikit-learn</li>
<li>Matplotlib</li>
<li>Seaborn</li>
<li>XGBoost</li>
<li>Flask</li>
<li>Imbalanced-learn</li>
</ul>

<h3>Frontend</h3>

<ul>
<li>HTML</li>
<li>CSS</li>
<li>Bootstrap</li>
</ul>

<h3>Backend</h3>

<ul>
<li>Flask</li>
</ul>

<hr>

<h2>🔄 MACHINE LEARNING PIPELINE</h2>

<pre>
Data Collection
      ↓
Data Cleaning
      ↓
Handling Missing Values
      ↓
Feature Engineering
      ↓
Categorical Encoding
      ↓
Feature Scaling
      ↓
Data Balancing (SMOTE)
      ↓
Model Training
      ↓
Hyperparameter Tuning
      ↓
Prediction System
      ↓
Flask Deployment
</pre>

<hr>

<h2>📌 FEATURE ENGINEERING</h2>

<ul>
<li>Handling Missing Values</li>
<li>Variable Transformation</li>
<li>Outlier Handling</li>
<li>Categorical Encoding</li>
<li>Feature Selection</li>
<li>Feature Scaling</li>
</ul>

<hr>

<h2>📌 MISSING VALUE HANDLING TECHNIQUES</h2>

<ul>
<li>Mean Imputation</li>
<li>Median Imputation</li>
<li>Mode Imputation</li>
<li>Constant Value Technique</li>
<li>End of Distribution Technique</li>
<li>Arbitrary Value Technique</li>
<li>Random Sample Imputation</li>
<li>KNN Imputation</li>
<li>Forward Fill</li>
<li>Backward Fill</li>
<li>Interpolation</li>
</ul>

<h3>✅ Final Technique Selected</h3>

<p><b>Mode Imputation</b></p>

<hr>

<h2>📌 VARIABLE TRANSFORMATION TECHNIQUES</h2>

<ul>
<li>Log Transformation</li>
<li>Box-Cox Transformation</li>
<li>Yeo-Johnson Transformation</li>
<li>Reciprocal Transformation</li>
<li>Square Root Transformation</li>
<li>Exponential Transformation</li>
<li>Cube Root Transformation</li>
<li>Arcsin Transformation</li>
</ul>

<hr>

<h2>📌 OUTLIER HANDLING TECHNIQUES</h2>

<ul>
<li>IQR Trimming</li>
<li>IQR-Based Capping</li>
<li>Mean & Standard Deviation Capping</li>
<li>5th & 95th Quantile Capping</li>
<li>Winsorization</li>
</ul>

<hr>

<h2>📌 FEATURE SELECTION</h2>

<ul>
<li>Constant Feature Technique</li>
<li>Quasi-Constant Feature Technique</li>
<li>Pearson Correlation Test</li>
</ul>

<hr>

<h2>📌 CATEGORICAL ENCODING</h2>

<ul>
<li>One-Hot Encoding</li>
<li>Target Encoding</li>
<li>Label Encoding</li>
<li>Ordinal Encoding</li>
</ul>

<hr>

<h2>⚖️ DATA BALANCING</h2>

<ul>
<li>Random Over Sampling</li>
<li>Random Under Sampling</li>
<li>SMOTE</li>
</ul>

<h3>✅ Final Technique Used</h3>

<p><b>SMOTE (Synthetic Minority Oversampling Technique)</b></p>

<hr>

<h2>📈 MODEL PERFORMANCE</h2>

<table border="1" cellpadding="10">

<tr>
<th>Metric</th>
<th>Score</th>
</tr>

<tr>
<td>Accuracy</td>
<td>76.65%</td>
</tr>

<tr>
<td>Precision</td>
<td>0.92</td>
</tr>

<tr>
<td>Recall</td>
<td>0.76</td>
</tr>

</table>

<h3>✅ Best Model</h3>

<p><b>Logistic Regression</b></p>

<h3>Best Parameters</h3>

<pre>
{
"C": 100,
"penalty": "l1",
"solver": "liblinear",
"max_iter": 500,
"class_weight": "balanced"
}
</pre>

<hr>

<h2>🖥️ FRONTEND & BACKEND</h2>

<h3>Frontend</h3>

<ul>
<li>Interactive HTML Forms</li>
<li>User-Friendly Interface</li>
<li>Real-Time Prediction Display</li>
</ul>

<h3>Backend</h3>

<ul>
<li>Flask Framework</li>
<li>Machine Learning Integration</li>
<li>Prediction Engine</li>
<li>Model Loading using Pickle</li>
</ul>

<hr>

<h2>📌 PREDICTION OUTPUT</h2>

<pre>
Churn Risk: Low Risk of Churn
Retention Probability: 91.73%
Churn Probability: 8.27%
</pre>

<hr>

<h2>📂 PROJECT STRUCTURE</h2>

<pre>
Customer-Churn-Prediction/
│
├── static/
├── templates/
│   └── index.html
├── model/
│   ├── model.pkl
│   ├── scaler.pkl
│
├── app.py
├── requirements.txt
├── README.md
└── dataset.csv
</pre>

<hr>

<h2>📌 CONCLUSION</h2>

<p>
The Customer Churn Prediction project successfully demonstrates the practical application of Machine Learning in identifying customers at risk of leaving telecom services.
</p>

<p>
Logistic Regression achieved the best performance with an accuracy of <b>76.65%</b>, high precision, and strong recall for churn prediction.
</p>

<p>
The trained model was integrated into a Flask-based web application to provide real-time customer churn prediction.
</p>

<hr>

<h2>🚀 FUTURE ENHANCEMENTS</h2>

<ul>
<li>Deep Learning Models (ANN, LSTM)</li>
<li>Interactive Dashboards</li>
<li>Cloud Deployment</li>
<li>Real-Time Data Pipelines</li>
<li>Automated Model Optimization</li>
</ul>

<hr>

<h2>📚 REFERENCES</h2>

<ul>
<li>Kaggle – Telco Customer Churn Dataset</li>
<li>Scikit-learn Documentation</li>
<li>XGBoost Documentation</li>
<li>Flask Documentation</li>
<li>Imbalanced-learn Documentation</li>
<li>Pandas Documentation</li>
<li>NumPy Documentation</li>
</ul>

<hr>

<h2>👨‍💻 AUTHOR</h2>

<p><b>Sunil Kumar Reddy</b></p>

<hr>

<h2>⭐ GITHUB</h2>

<p>If you like this project, give it a ⭐ on GitHub!</p>
