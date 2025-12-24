import pandas as pd

def load_home_data():
    return pd.read_csv("Data/karachi_data.csv")

def load_shop_data():
    return pd.read_csv("Data/shops_karachi.csv")
