"""Machine-learning demonstration model for monthly footprint estimation."""
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

NUMERIC = ["electricity_kwh", "car_km", "public_transport_km", "flight_segments", "waste_kg", "household_size"]
CATEGORICAL = ["diet"]

def load_model(csv_path):
    data = pd.read_csv(csv_path)
    X = data[NUMERIC + CATEGORICAL]
    y = data["total_kg_co2e"].clip(lower=0)
    preprocessor = ColumnTransformer([
        ("num", SimpleImputer(strategy="median"), NUMERIC),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore"))
        ]), CATEGORICAL)
    ])
    model = Pipeline([
        ("preprocess", preprocessor),
        ("regressor", RandomForestRegressor(n_estimators=140, min_samples_leaf=2,
                                             max_depth=14, random_state=42, n_jobs=-1))
    ])
    return model.fit(X, y)

def predict_monthly(model, inputs):
    frame = pd.DataFrame([{key: inputs[key] for key in NUMERIC + CATEGORICAL}])
    return max(0.0, float(model.predict(frame)[0]))
