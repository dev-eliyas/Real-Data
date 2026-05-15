import joblib

class TrainPipeline:
   def __init__(self,demand_model,risk_model):
       self.demand_model = demand_model
       self.risk_model = risk_model       
        
   def save_model(self):
        joblib.dump(self.demand_model,"artifacts/models/demand_model.pkl")

        joblib.dump(self.risk_model,"artifacts/models/risk_model.pkl")
    
   def run(self,train_df):
       df = train_df.copy()
       x = df.drop(columns=["risk","demand"])

       y_risk = df["risk"]
       y_demand = df["demand"]

       self.demand_model.train(x,y_demand)

       self.risk_model.train(x,y_risk)

       self.save_model()