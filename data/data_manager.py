import pandas as pd
import numpy as np
from pathlib import Path

class DataManager:
    def __init__(self,path: Path):
        self.path = path
        self.cache = None

    def load_data(self):
        if self.cache is None:
            self.cache = pd.read_csv("data.csv")
        return self.cache.copy()

    def save_data(self,df: pd.DataFrame):
        if df.empty:
            raise ValueError("failed save")
        df.to_csv(self.path,index=False)
    
    def validata_schema(self,df: pd.DataFrame,required_cols: list):
        missing = [c for c in required_cols if c not in df.columns]
        if missing:
            raise ValueError(f"Missing columns: {missing}")
    def get_data(self) -> pd.DataFrame:
        df = self.load_data()
        
        required = ["day","product_id","quantity","price","cost"]
        self.validata_schema(df,required)

        return df

    def split_by_time(self,df: pd.DataFrame, cutoff: int):
        trian = df[df["day"] <= cutoff].copy()
        inference = df[df["day"] > cutoff].copy()
        return trian,inference

    def generate_fallback_data(self,n=500):
         np.random.seed(42)
         
         customers = [f"C{i}" for i in range(1,21)]
         
         products = [f"P{i}" for i in range(1,16)]
         
         data = pd.DataFrame({
            "customers_id": np.random.choice(customers,n),
            "product_id":np.random.choice(products,n),
            "quantity": np.random.randint(1,30,n),
            "day": np.random.randint(1,60,n),
            "price": np.random.randint(5,50,n),
            "cost": np.random.randint(1,30,n),
            "category": np.random.choice(["food","drink","snack"],n),
            "risk" : np.random.randint(1, 100, n),
            "demand" : np.random.randint(1, 100, n),
            })
         return data