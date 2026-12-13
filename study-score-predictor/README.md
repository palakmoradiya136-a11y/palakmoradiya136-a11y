# Study Score Predictor 📚

A small supervised-learning regression demo that estimates a score from study hours, attendance, and a previous score.

## ML workflow
- Read the included illustrative CSV dataset
- Split records into training and testing subsets
- Train a Linear Regression model
- Report MAE and R² on the held-out sample
- Estimate a sample score

## Tech
Python · pandas · scikit-learn · Regression

## Run
```bash
python -m pip install -r requirements.txt
python predictor.py
```

**Important:** The CSV values are synthetic examples created for learning. This model is not validated for real students and must not be used to judge academic outcomes.
