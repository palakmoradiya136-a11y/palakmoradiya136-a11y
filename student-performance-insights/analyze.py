"""Explore illustrative student scores using pandas."""
from pathlib import Path
import pandas as pd

DATA_FILE = Path(__file__).with_name("students.csv")

def main() -> None:
    df = pd.read_csv(DATA_FILE)
    subjects = ["math", "science", "english"]

    df["average"] = df[subjects].mean(axis=1)
    subject_averages = df[subjects].mean().sort_values(ascending=False)

    print("\nSTUDENT PERFORMANCE INSIGHTS")
    print("=" * 32)
    print("\nAverage score by subject:")
    print(subject_averages.round(1).to_string())

    print("\nStudent averages:")
    print(df[["student", "average"]].sort_values("average", ascending=False).to_string(index=False))

    strongest = subject_averages.index[0]
    print(f"\nHighest class average: {strongest.title()} ({subject_averages.iloc[0]:.1f})")
    print(f"Overall class average: {df[subjects].to_numpy().mean():.1f}")

if __name__ == "__main__":
    main()
