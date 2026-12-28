# Customer Churn Prediction & Analytics
A machine learning and deep learning project that predicts whether a bank customer is likely to leave the bank using customer demographics, account details, and financial information.
## Live Application
[Launch ChurnSight – Streamlit App](https://churnsight-harshkapoor.streamlit.app/)
## Annotated Jupyter Notebooks
The project includes six notebooks with step-by-step explanations, code, data analysis, and model development.
1. [01 - Data Ingestion & Cleaning](01_Data_Ingestion_Cleaning.ipynb)
2. [02 - Churn Exploratory Data Analysis](02_Churn_EDA.ipynb)
3. [03 - Model Building Basics](03_Model_Building_Basics.ipynb)
4. [04 - Churn Model & Evaluation](04_Churn_Model.ipynb)
5. [05 - Artificial Neural Network Model](05_ANN_Model.ipynb)
6. [06 - Customer Churn Prediction](06_Prediction.ipynb)
## Project Workflow
1. Data Ingestion and SQLite Database
2. Data Cleaning and Feature Engineering
3. Exploratory Data Analysis
4. Customer Segmentation using K-Means
5. Machine Learning Model Training
6. Hyperparameter Tuning and Ensemble Learning
7. Artificial Neural Network
8. Single and Batch Customer Predictions
## Model Performance
- Selected Model: Stacking Ensemble
- Test ROC-AUC: 0.869
- ANN ROC-AUC: 0.849
The Stacking Ensemble achieved the best ROC-AUC score among the evaluated models.
## Run Streamlit App Locally
    cd streamlit_app
    pip install -r requirements.txt
    streamlit run Home.py
## Technologies
Python, Pandas, NumPy, Scikit-learn, TensorFlow, Keras, Matplotlib, Seaborn, SQLite, Streamlit.
## Notes
- Scikit-learn is pinned to version 1.9.1 because the saved model was created using this version.
- The model comparison notebook retains its earlier saved outputs.
## Disclaimer
This project is intended for educational and research purposes. Predictions are estimates and should not be considered financial or banking advice.
