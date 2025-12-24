import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from location_rank import SHOP_LOCATION_RANK
from preprocess_house import clean_price

def preprocess_shop(df):
    df = df.copy()

    # ---- DEBUG (safe to keep or remove later) ----
    print("Shop CSV columns:", df.columns.tolist())

    # ---- CLEAN PRICE ----
    df["price"] = df["price"].apply(clean_price)

    # ---- FLEXIBLE SIZE HANDLING ----
    size_col = None
    for col in df.columns:
        if "size" in col.lower():
            size_col = col
            break

    if size_col is None:
        raise ValueError("❌ No size column found in shop CSV")

    df[size_col] = (
        df[size_col]
        .astype(str)
        .str.lower()
        .str.replace("sq. yd", "", regex=False)
        .str.replace("sq yd", "", regex=False)
        .str.replace("sq yards", "", regex=False)
        .str.replace("sq ft", "", regex=False)
        .str.replace("sqft", "", regex=False)
        .str.strip()
    )

    df["Size/Area"] = pd.to_numeric(df[size_col], errors="coerce")

    # ---- LOCATION RANK ----
    df["location_rank"] = (
        df["Address"]
        .astype(str)
        .str.lower()
        .map(SHOP_LOCATION_RANK)
        .fillna(30)
    )

    # ---- DROP ONLY REQUIRED NaNs ----
    df = df.dropna(subset=["price", "Size/Area"])

    if len(df) < 5:
        raise ValueError("❌ Not enough valid shop records after cleaning")

    # ---- FEATURES ----
    X = df[["Size/Area", "location_rank"]]
    y = df["price"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    return X_train, X_test, y_train, y_test, scaler
