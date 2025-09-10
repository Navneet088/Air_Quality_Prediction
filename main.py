#Air qulality prediction 
import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
MODEL_FILE = "model.pkl"
# Load preprocessed data
df = pd.read_csv("AQI_Cleaned.csv")
# Define all target columns
target_cols = ['AQI_Bucket']
# Features and targets
X = df.drop(columns=target_cols).copy()
y = df[target_cols].copy()
# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# Train or load model
if not os.path.exists(MODEL_FILE):
    print("Training model...")
    model_rf = DecisionTreeClassifier(random_state=42)
    model_rf.fit(X_train, y_train)
    joblib.dump(model_rf, MODEL_FILE)
    print("Model trained and saved as 'model.pkl'")
else:
    print("Loading saved model...")
    model_rf = joblib.load(MODEL_FILE)

# Save test features
X_test.to_csv("input.csv", index=False)
print("'input.csv' saved (test features only).")


# Run inference
print("Running inference...")
predictions = model_rf.predict(X_test)

# Save predictions and actuals for all targets
output_df = X_test.copy()
col = target_cols[0]
output_df[f'Predicted_{col}'] = predictions
output_df[f'Actual_{col}'] = y_test[col].values 
output_df.to_csv("output1.csv", index=False)
print("'output.csv' saved (test features + predictions for all targets).")
