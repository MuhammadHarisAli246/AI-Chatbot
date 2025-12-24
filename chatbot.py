import joblib
import numpy as np
from location_rank import HOUSE_LOCATION_RANK, SHOP_LOCATION_RANK

home_model = joblib.load("models/home_model.pkl")
home_scaler = joblib.load("models/home_scaler.pkl")
shop_model = joblib.load("models/shop_model.pkl")
shop_scaler = joblib.load("models/shop_scaler.pkl")

def predict_price(data):
    prop = data["property"]
    location = data["location"].lower()
    area = float(data["area"])
    luxury = data["luxury"]

    if prop == "house":
        rooms = int(data["rooms"])
        rank = HOUSE_LOCATION_RANK.get(location, 30)
        X = home_scaler.transform([[area, rooms, rank]])
        price = home_model.predict(X)[0]
    else:
        rank = SHOP_LOCATION_RANK.get(location, 30)
        X = shop_scaler.transform([[area, rank]])
        price = shop_model.predict(X)[0]

    if luxury == "luxury":
        price *= 1.3

    price = max(price, 500_000)
    return round(price, 2)
