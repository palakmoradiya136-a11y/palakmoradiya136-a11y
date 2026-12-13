"""Illustrative score regression with scikit-learn."""
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

DATA_FILE = Path(__file__).with_name("students.csv")
FEATURES = ["study_hours", "attendance_percent", "previous_score"]
TARGET = "final_score"

def main() -> None:
    data = pd.read_csv(DATA_FILE)
    X_train, X_test, y_train, y_test = train_test_split(
        data[FEATURES], data[TARGET], test_size=0.25, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print("STUDY SCORE PREDICTOR (SYNTHETIC DATA)")
    print("=" * 40)
    print(f"Mean Absolute Error: {mean_absolute_error(y_test, predictions):.2f}")
    print(f"R² score: {r2_score(y_test, predictions):.3f}")

    example = pd.DataFrame([{
        "study_hours": 5,
        "attendance_percent": 80,
        "previous_score": 68,
    }])
    estimate = model.predict(example)[0]
    print(f"Illustrative estimated score: {estimate:.1f}")

if __name__ == "__main__":
    main()
