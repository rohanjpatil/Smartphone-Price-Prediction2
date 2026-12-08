📱 Smartphone Price Prediction
Predict Smartphone Prices Using Machine Learning

An end-to-end Machine Learning project that predicts smartphone prices based on their hardware specifications using Multiple Linear Regression. The project includes data analysis, model development, evaluation, and an interactive Streamlit web application.

<p align="center">
<img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Machine%20Learning-Regression-orange" />
<img src="https://img.shields.io/badge/Scikit--Learn-ML-blue?logo=scikitlearn" />
<img src="https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit&logoColor=white" />
</p>

🌟 Project Overview

Smartphone prices vary depending on several specifications, including brand, RAM, storage, battery capacity, camera quality, display size, and performance.

The objective of this project is to build a Machine Learning model that estimates smartphone prices in Indian Rupees (₹) based on these specifications.

A Multiple Linear Regression model is trained using smartphone specifications and deployed through an interactive Streamlit application where users can configure a smartphone and instantly receive a predicted price.

🖥️ Application Preview

<p align="center">
<img src="screenshots/smartphone-predictor.png" alt="Smartphone Price Predictor Dashboard" width="100%" />
</p>

Interactive Streamlit dashboard for smartphone price prediction.

✨ Key Features
📱 Interactive smartphone specification selection.
🤖 Price prediction using Multiple Linear Regression.
💰 Predicted price displayed in Indian Rupees (INR).
🏷️ Automatic smartphone price classification:
Budget
Mid-range
Premium
Flagship
📊 Interactive feature contribution visualization.
📈 Model coefficient analysis.
🎨 Clean and responsive Streamlit interface.
🛠️ Technology Stack
Technology	Purpose
Python	Programming language
Pandas	Data manipulation and analysis
NumPy	Numerical operations
Matplotlib	Data visualization
Seaborn	Statistical visualization
Scikit-learn	Machine Learning
Streamlit	Web application development
Altair	Interactive charts
Joblib	Model serialization
📂 Project Structure
text
Smartphone-Price-Prediction2/
│
├── Smarphone Price Prediction (MLR).ipynb
│       # Data analysis and model development
│
├── smartphone_prices_mlr.csv
│       # Smartphone dataset
│
├── model.joblib
│       # Trained Machine Learning model
│
├── app.py
│       # Streamlit web application
│
├── screenshots/
│       └── smartphone-predictor.png
│           # Application screenshot
│
├── requirements.txt
│       # Project dependencies
│
└── README.md

📊 Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the dataset and identify relationships between smartphone specifications and their prices.

The following visualizations were created:

1. Smartphone Price Distribution

A histogram with KDE was used to understand the distribution of smartphone prices.

2. Price Comparison by Brand

A boxplot was used to compare smartphone prices across different brands.

3. Feature Correlation Analysis

A correlation heatmap was generated to examine relationships between numerical features.

⚙️ Data Preprocessing

The following preprocessing steps were performed:

Loaded the smartphone dataset using Pandas.
Checked for duplicate records and missing values.
Removed the phone_id column as it is an identifier rather than a predictive feature.
Converted the categorical brand feature into numerical variables using One-Hot Encoding.
Used drop_first=True to avoid redundant dummy variables.
🧠 Machine Learning Model

Algorithm: Multiple Linear Regression

Multiple Linear Regression was selected to estimate smartphone prices based on multiple independent variables.

Input Features
Feature	Description
Brand	Smartphone manufacturer
RAM (GB)	Random Access Memory
Storage (GB)	Internal storage capacity
Battery (mAh)	Battery capacity
Screen Size	Display size in inches
Refresh Rate (Hz)	Display refresh rate
Rear Camera (MP)	Main camera resolution
Front Camera (MP)	Selfie camera resolution
AnTuTu Score (k)	Benchmark performance score
5G Support	5G connectivity availability
Model Training

The dataset was divided into training and testing sets.

Training Data: 80%
Testing Data: 20%
Random State: 42
Model: LinearRegression()

The model was trained using the training dataset and evaluated on the unseen testing dataset.

📈 Model Performance

The trained Multiple Linear Regression model achieved the following evaluation results:

Evaluation Metric	Result
R² Score	97.17%
Root Mean Squared Error (RMSE)	5,754
Mean Squared Error (MSE)	33,104,965
Performance Interpretation
R² Score (97.17%): The model explains approximately 97.17% of the variance in smartphone prices on the test dataset.
RMSE (₹5,754): The root mean squared prediction error is approximately ₹5,754.
MSE (33,104,965): Measures the average squared prediction error.

Overall, the results indicate that the model captures the relationship between smartphone specifications and prices effectively on the test dataset.

🚀 Streamlit Web Application

The trained model is integrated into a Streamlit application using Joblib.

How It Works
Select a smartphone brand.
Configure the smartphone specifications.
Click the Predict Price button.
View the estimated smartphone price.
Explore the feature contribution chart to understand how individual specifications influence the prediction.
Interactive Visualizations

The application includes two main tabs:

1. Prediction

Predicted smartphone price.
Smartphone price category.
Selected specification summary.
Feature-wise price contribution chart.

2. How the Model Thinks

Regression coefficient visualization.
Estimated price impact of individual features.
Comparison of brand coefficients against Apple, the baseline brand.
💻 Installation and Usage

Follow these steps to run the project locally.

1. Clone the Repository
bash
git clone https://github.com/rohanjpatil/Smartphone-Price-Prediction2.git

2. Navigate to the Project Directory
bash
cd Smartphone-Price-Prediction2

3. Create a Virtual Environment (Optional)
bash
python -m venv venv


Activate the environment:

Windows:

bash
venv\Scripts\activate


Mac/Linux:

bash
source venv/bin/activate

4. Install Dependencies
bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit altair joblib

5. Run the Streamlit Application
bash
streamlit run app.py


The application will open in your browser.

Note: Ensure that model.joblib and app.py are in the same project directory.

📌 Future Improvements
Experiment with advanced regression algorithms.
Perform hyperparameter tuning and cross-validation.
Compare different machine learning models.
Add additional smartphone specifications.
Improve prediction performance using larger datasets.
Deploy the application publicly.
🎯 Conclusion

This project demonstrates an end-to-end Machine Learning workflow, starting from exploratory data analysis and preprocessing to model development, evaluation, and deployment.

By combining Multiple Linear Regression with an interactive Streamlit application, the project provides a simple and intuitive way to estimate smartphone prices based on their specifications.

It also demonstrates practical applications of Python, Machine Learning, data visualization, and model deployment.

👨‍💻 Author

Rohan J. Patil

GitHub: @rohanjpatil

Project Repository: Smartphone Price Prediction

<p align="center">
⭐ If you find this project interesting, consider giving the repository a star!
</p>
