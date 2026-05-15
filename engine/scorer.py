import pandas as pd
import numpy as np
class DecisionEngine:

    def compute_score(self,df):
        df = df.copy()

        df["score"] = (
            0.35 * df["demand"] +
            0.25 * df["profit"] +
            0.15 * df["velocity"] +
            0.15 * df["trend"] -
            0.10 * df["risk"]
        )
        return df

    def ranking(self,df):
        df = df.copy()
        df = df.sort_values(by="score",ascending=False)
        return df

    def make_decision(self,df,threshold: float):
        df = df.copy()
        df["status"] = np.where(df["score"] >= threshold,"recommand","warning")
        return df