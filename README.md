# Customer Churn Prediction Project

Predicts which bank customers are likely to leave (`Exited = 1`).

## Project flow (run in this order)
1. `01_Data_Ingestion_Cleaning_Annotated.ipynb`: SQL (SQLite), cleaning, feature binning.
2. `02_Churn_EDA_Annotated.ipynb`: EDA, groupby/pivot, statistics, K-Means segments.
3. `03_Model_Building_Basics_Annotated.ipynb`: preprocessing, LogReg, Naive Bayes, KNN, Decision Tree, pipelines.
4. `04_Churn_Model_Annotated.ipynb`: model comparison, tuning, ensembles, threshold, export.
5. `05_ANN_Model_Annotated.ipynb`: neural network, Adam vs SGD.
6. `06_Prediction_Annotated.ipynb`: single and batch scoring.

## App
    cd streamlit_app
    pip install -r requirements.txt
    streamlit run Home.py

## Result
Selected model: Stacking Ensemble, test ROC-AUC 0.869 (ANN: 0.849).

## Notes
- `scikit-learn` is pinned to 1.9.1 because the saved model was made with it.
- The model comparison notebook keeps its earlier saved outputs.
