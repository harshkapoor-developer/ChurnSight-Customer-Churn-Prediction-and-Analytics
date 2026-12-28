# Customer Churn Prediction Project

Predicts which bank customers are likely to leave (`Exited = 1`).

## Project flow (run in this order)
1. `01_Data_Ingestion_Cleaning.ipynb`: SQL (SQLite), cleaning, feature binning.
2. `02_Churn_EDA.ipynb`: EDA, groupby/pivot, statistics, K-Means segments.
3. `03_Model_Building_Basics.ipynb`: preprocessing, LogReg, Naive Bayes, KNN, Decision Tree, pipelines.
4. `04_Churn_Model.ipynb`: model comparison, tuning, ensembles, threshold, export.
5. `05_ANN_Model.ipynb`: neural network, Adam vs SGD.
6. `06_Prediction.ipynb`: single and batch scoring.

## App
    cd streamlit_app
    pip install -r requirements.txt
    streamlit run Home.py

## Result
Selected model: Stacking Ensemble, test ROC-AUC 0.869 (ANN: 0.849).

## Notes
- `scikit-learn` is pinned to 1.9.1 because the saved model was made with it.
- The model comparison notebook keeps its earlier saved outputs.

## Live Demo
[Launch ChurnSight](https://churnsight-harshkapoor.streamlit.app/)

