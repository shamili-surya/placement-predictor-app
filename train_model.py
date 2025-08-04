import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Load your dataset
df = pd.read_csv("placement_prediction_dataset.csv")

# Select features and target
X = df[["CGPA", "Internships", "Projects", "Communication_Score", "Aptitude_Score"]]
y = df["Placement"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "placement_model.pkl")
print("✅ Model trained and saved as placement_model.pkl")
