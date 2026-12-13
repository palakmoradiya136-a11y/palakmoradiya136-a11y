"""Train and evaluate a KNN model on the built-in Iris dataset."""
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report

def main() -> None:
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.25, random_state=42, stratify=iris.target
    )

    model = KNeighborsClassifier(n_neighbors=5)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print("IRIS SPECIES CLASSIFIER")
    print("=" * 28)
    print(f"Test accuracy: {accuracy_score(y_test, predictions):.2%}")
    print("\nClassification report:")
    print(classification_report(y_test, predictions, target_names=iris.target_names))

    sample = [[5.1, 3.5, 1.4, 0.2]]
    predicted_species = iris.target_names[model.predict(sample)[0]]
    print(f"Sample flower prediction: {predicted_species}")

if __name__ == "__main__":
    main()
