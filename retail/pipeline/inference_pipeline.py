import joblib

class InferencePipeline:
    def __init__(self):
        self.demand_model = None
        self.risk_model = None

    def load_models(self,demand_path,risk_path):
        self.demand_model = joblib.load(demand_path)
        self.risk_model = joblib.load(risk_path)

    def run(self,inference_df):
        inference_df = inference_df.copy()

        x = inference_df.drop(columns=["risk","demand"])

        inference_df["predicted_demand"] = self.demand_model.predict(x)
        inference_df["predicted_risk"] = self.risk_model.predict(x)

        return inference_df