import streamlit as st
from pathlib import Path
from data.data_manager import DataManager
from features.feature_engine import FeatureEngine
from models.demand_model import DemandModel
from models.risk_model import RiskModel
from retail.pipeline.train_pipeline import TrainPipeline
from retail.pipeline.inference_pipeline import InferencePipeline
from engine.scorer import DecisionEngine


data_path = Path("data.csv")
demand_path = Path("artifacts/models/demand_model.pkl")
risk_path = Path("artifacts/models/risk_model.pkl")

def main():

    try:
        manager = DataManager(data_path)

        df = manager.generate_fallback_data()

        train_df,inference_df = manager.split_by_time(df,40)

        feature_engine = FeatureEngine()

        train_df = feature_engine.build_features(train_df)
        train_df = feature_engine.encode(train_df)

        inference_df = feature_engine.build_features(inference_df)
        inference_df = feature_engine.encode(inference_df)

        demand_model = DemandModel()

        risk_risk = RiskModel()

        train = TrainPipeline(demand_model,risk_risk)

        train.run(train_df)

        inference = InferencePipeline()

        inference.load_models(demand_path,risk_path)

        inference_df = inference.run(inference_df)

        decision = DecisionEngine()

        result_df = decision.compute_score(inference_df)
        result_df = decision.make_decision(result_df, 80.0)
        result_df = decision.ranking(result_df)

        st.subheader("Result")
        st.write(result_df)



    except Exception as e:
        print(f"System crashed: {e}")

    finally:
        print("finished")

if __name__ == "__main__":
    main()