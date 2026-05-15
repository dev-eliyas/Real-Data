import pandas as pd
import numpy as np

class FeatureEngine:
    def __init__(self):
        pass

    def compute_profit(self,df: pd.DataFrame):
        df = df.copy()
        df["profit"] = (df["price"] - df["cost"]) * df["quantity"]
        return df
    
    def compute_margin(self,df: pd.DataFrame):
        df = df.copy()
        df["margin"] = (df["price"] - df["cost"]) / df["price"]
        return df
    
    def compute_velocity(self,df: pd.DataFrame):
        df = df.copy()
        velocity = df.groupby("product_id")["quantity"].sum() / df.groupby("product_id")["day"].nunique()
        df = df.merge(velocity.rename("velocity"), on="product_id")
        return df
        
    def compute_trend(self,df: pd.DataFrame):
        df = df.copy()
        trend = df.groupby("product_id")["quantity"].apply(
            lambda x: x.pct_change().mean()
        )
        df = df.merge(trend.rename("trend"),on="product_id")
        return df
    
    def compute_seasonality(self,df: pd.DataFrame):
        df = df.copy()
        df["seasonality"] = df["day"] % 7
        return df
    
    def build_features(self,df: pd.DataFrame):
        df = df.copy()
        df = self.compute_profit(df)
        df = self.compute_margin(df)
        df = self.compute_velocity(df)
        df = self.compute_trend(df)
        df = self.compute_seasonality(df)
        return df
    def encode(self,df: pd.DataFrame):
        df = df.copy()
        df["customers_id"] = df["customers_id"].astype("category")
        df["product_id"] = df["product_id"].astype("category")
        df["category"] = df["category"].astype("category")
        return df