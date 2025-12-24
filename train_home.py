import joblib
from data_loader import load_home_data
from preprocess_house import preprocess_house
from model import build_model
from sklearn.metrics import r2_score

def train_home():
    df = load_home_data()
    X_train, X_test, y_train, y_test, scaler = preprocess_house(df)

    model = build_model()
    model.fit(X_train, y_train)

    print("🏠 Home R² Score:", r2_score(y_test, model.predict(X_test)))

    joblib.dump(model, "models/home_model.pkl")
    joblib.dump(scaler, "models/home_scaler.pkl")
