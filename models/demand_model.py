from xgboost import XGBRegressor


class DemandModel:
    def __init__(self):
        self.model = XGBRegressor(enable_categorical=True, tree_method="hist")

    def train(self, x, y):
        self.model.fit(x, y)

    def predict(self, x):
        return self.model.predict(x)
