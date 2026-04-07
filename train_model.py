import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# 1. Load dataset
df = pd.read_csv("black_ice_synthetic_dataset.csv")

# 2. Features (inputs)
X = df[["surface_temp_c", "air_temp_c", "humidity_percent"]]

# 3. Target (output)
y = df["label"]

# 4. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Create model
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=5,
    random_state=42
)

# 6. Train model
model.fit(X_train, y_train)

# 7. Test model
y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nReport:\n", classification_report(y_test, y_pred))

# 8. Save model
joblib.dump(model, "black_ice_model.pkl")

print("\nModel saved as black_ice_model.pkl")