# AI-POWERED-CUSTOMER-RETENTION-SYSTEM
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI-Powered Customer Retention Prediction System</title>

<style>
body{
    font-family: Arial, sans-serif;
    margin:0;
    padding:0;
    background:#f4f7fb;
    color:#333;
    line-height:1.7;
}

header{
    background:linear-gradient(135deg,#0f4c81,#1d7dd8);
    color:white;
    padding:40px 20px;
    text-align:center;
}

header h1{
    margin:0;
    font-size:42px;
}

header p{
    font-size:18px;
    margin-top:10px;
}

.container{
    width:90%;
    max-width:1200px;
    margin:auto;
    padding:30px 0;
}

.section{
    background:white;
    margin-bottom:25px;
    padding:25px;
    border-radius:12px;
    box-shadow:0 2px 10px rgba(0,0,0,0.08);
}

.section h2{
    color:#0f4c81;
    margin-bottom:15px;
    border-left:6px solid #1d7dd8;
    padding-left:10px;
}

ul{
    padding-left:20px;
}

table{
    width:100%;
    border-collapse:collapse;
    margin-top:15px;
}

table th, table td{
    border:1px solid #ddd;
    padding:12px;
    text-align:left;
}

table th{
    background:#0f4c81;
    color:white;
}

.code-box{
    background:#272822;
    color:#f8f8f2;
    padding:15px;
    border-radius:8px;
    overflow-x:auto;
}

footer{
    background:#0f4c81;
    color:white;
    text-align:center;
    padding:20px;
    margin-top:30px;
}

.badge{
    display:inline-block;
    background:#1d7dd8;
    color:white;
    padding:8px 15px;
    margin:5px;
    border-radius:25px;
    font-size:14px;
}
</style>
</head>

<body>

<header>
    <h1>AI-Powered Customer Retention Prediction System</h1>
    <p>Machine Learning Based Customer Churn Prediction Web Application</p>

    <div>
        <span class="badge">Machine Learning</span>
        <span class="badge">Customer Churn</span>
        <span class="badge">Flask</span>
        <span class="badge">Logistic Regression</span>
    </div>
</header>

<div class="container">

    <div class="section">
        <h2>📌 Project Overview</h2>

        <p>
        Customer retention is important for maintaining business growth and profitability. 
        This project presents an AI-Powered Customer Retention Prediction System developed 
        using advanced Machine Learning techniques to identify customers who are likely to churn.
        </p>

        <p>
        The system follows a complete Machine Learning pipeline including:
        data cleaning, feature engineering, missing value handling, scaling,
        data balancing, model training, hyperparameter tuning, and Flask deployment.
        </p>
    </div>

    <div class="section">
        <h2>🚀 Features</h2>

        <ul>
            <li>Customer churn prediction using Machine Learning</li>
            <li>Feature engineering and preprocessing pipeline</li>
            <li>Handling missing values and outliers</li>
            <li>Data balancing using SMOTE</li>
            <li>Hyperparameter tuning using GridSearchCV</li>
            <li>Flask-based web application</li>
            <li>Real-time prediction system</li>
        </ul>
    </div>

    <div class="section">
        <h2>📊 Dataset Information</h2>

        <table>
            <tr>
                <th>Attribute</th>
                <th>Details</th>
            </tr>

            <tr>
                <td>Dataset</td>
                <td>Telco Customer Churn</td>
            </tr>

            <tr>
                <td>Total Records</td>
                <td>7043</td>
            </tr>

            <tr>
                <td>Total Features</td>
                <td>21</td>
            </tr>

            <tr>
                <td>Target Variable</td>
                <td>Churn</td>
            </tr>
        </table>
    </div>

    <div class="section">
        <h2>🧠 Machine Learning Algorithms Used</h2>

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
    </div>

    <div class="section">
        <h2>⚙️ Technologies Used</h2>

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
    </div>

    <div class="section">
        <h2>🔄 Machine Learning Pipeline</h2>

        <div class="code-box">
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
        </div>
    </div>

    <div class="section">
        <h2>📈 Model Performance</h2>

        <table>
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

        <p><strong>Logistic Regression</strong></p>

        <h3>Best Parameters</h3>

        <div class="code-box">
<pre>
{
    "C": 100,
    "penalty": "l1",
    "solver": "liblinear",
    "max_iter": 500,
    "class_weight": "balanced"
}
</pre>
        </div>
    </div>

    <div class="section">
        <h2>📂 Project Structure</h2>

        <div class="code-box">
<pre>
Customer-Churn-Prediction/
│
├── static/
├── templates/
│   └── index.html
├── model/
│   ├── model.pkl
│   └── scaler.pkl
├── app.py
├── requirements.txt
├── README.md
└── dataset.csv
</pre>
        </div>
    </div>

    <div class="section">
        <h2>📌 Data Preprocessing</h2>

        <h3>Missing Value Handling</h3>

        <ul>
            <li>Mean Imputation</li>
            <li>Median Imputation</li>
            <li>Mode Imputation</li>
            <li>KNN Imputation</li>
            <li>Random Sample Imputation</li>
        </ul>

        <h3>Feature Scaling</h3>

        <ul>
            <li>StandardScaler</li>
            <li>MinMaxScaler</li>
            <li>RobustScaler</li>
        </ul>

        <h3>Outlier Handling</h3>

        <ul>
            <li>IQR Capping</li>
            <li>Quantile Capping</li>
            <li>Winsorization</li>
        </ul>

        <h3>Encoding Techniques</h3>

        <ul>
            <li>One-Hot Encoding</li>
            <li>Ordinal Encoding</li>
            <li>Target Encoding</li>
            <li>Label Encoding</li>
        </ul>
    </div>

    <div class="section">
        <h2>⚖️ Data Balancing</h2>

        <p>
        The dataset was imbalanced, so the following balancing techniques were evaluated:
        </p>

        <ul>
            <li>Random Over Sampling</li>
            <li>Random Under Sampling</li>
            <li>SMOTE</li>
        </ul>

        <p><strong>Final Technique Used:</strong> SMOTE</p>
    </div>

    <div class="section">
        <h2>🖥️ Frontend & Backend</h2>

        <h3>Frontend</h3>

        <ul>
            <li>HTML forms for customer input</li>
            <li>User-friendly interface</li>
            <li>Real-time prediction display</li>
        </ul>

        <h3>Backend</h3>

        <ul>
            <li>Flask framework</li>
            <li>Loads trained ML model</li>
            <li>Processes user data</li>
            <li>Generates churn predictions</li>
        </ul>
    </div>

    <div class="section">
        <h2>📌 Prediction Example</h2>

        <div class="code-box">
<pre>
Churn Risk: Low Risk of Churn
Retention Probability: 91.73%
Churn Probability: 8.27%
</pre>
        </div>
    </div>

    <div class="section">
        <h2>📷 Application Screenshot</h2>

        <center>
            <img src="images/project_output.png" width="80%">
        </center>
    </div>

    <div class="section">
        <h2>📌 Conclusion</h2>

        <p>
        The Customer Churn Prediction project successfully demonstrates the practical
        application of Machine Learning in identifying customers at risk of leaving telecom services.
        </p>

        <p>
        Logistic Regression achieved the best performance and was deployed using Flask
        for real-time prediction.
        </p>
    </div>

    <div class="section">
        <h2>🚀 Future Enhancements</h2>

        <ul>
            <li>Deep Learning models (ANN, LSTM)</li>
            <li>Interactive dashboards</li>
            <li>Cloud deployment</li>
            <li>Real-time data pipelines</li>
        </ul>
    </div>

    <div class="section">
        <h2>📚 References</h2>

        <ul>
            <li>Kaggle Telco Customer Churn Dataset</li>
            <li>Scikit-learn Documentation</li>
            <li>XGBoost Documentation</li>
            <li>Flask Documentation</li>
            <li>Imbalanced-learn Documentation</li>
        </ul>
    </div>

</div>

<footer>
    <h3>👨‍💻 Author: Sunil Kumar Reddy</h3>
    <p>⭐ If you like this project, give it a star on GitHub!</p>
</footer>

</body>
</html>
