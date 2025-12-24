import joblib
from data_loader import load_shop_data
from preprocess_shop import preprocess_shop
from model import build_model
from sklearn.metrics import r2_score

def train_shop():
    df = load_shop_data()
    X_train, X_test, y_train, y_test, scaler = preprocess_shop(df)

    model = build_model()
    model.fit(X_train, y_train)

    print("🛍 Shop R² Score:", r2_score(y_test, model.predict(X_test)))

    joblib.dump(model, "models/shop_model.pkl")
    joblib.dump(scaler, "models/shop_scaler.pkl")
