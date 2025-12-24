import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from location_rank import HOUSE_LOCATION_RANK

def clean_price(p):
    p = str(p).lower().replace("pkr", "").strip()
    if "crore" in p:
        return float(p.replace("crore", "")) * 10_000_000
    if "lakh" in p:
        return float(p.replace("lakh", "")) * 100_000
    return pd.to_numeric(p, errors="coerce")

def preprocess_house(df):
    df = df.copy()

    df["price"] = df["price"].apply(clean_price)

    df["Size/Area"] = (
        df["Size/Area"].astype(str)
        .str.lower()
        .str.replace("sq. yd", "")
        .str.replace("sq yd", "")
        .str.replace("yards", "")
        .str.strip()
    )
    df["Size/Area"] = pd.to_numeric(df["Size/Area"], errors="coerce")

    df["Bedrooms"] = pd.to_numeric(df["Bedrooms"], errors="coerce")

    df["location_rank"] = df["Address"].str.lower().map(HOUSE_LOCATION_RANK).fillna(30)

    df = df.dropna()

    X = df[["Size/Area", "Bedrooms", "location_rank"]]
    y = df["price"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    return X_train, X_test, y_train, y_test, scaler
