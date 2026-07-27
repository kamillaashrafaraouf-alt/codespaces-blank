import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

data = pd.read_csv("dataset.csv")
X = data[['Bedrooms', 'Bathrooms', 'SquareFeet']]
y = data['Price']

model = RandomForestRegressor()
model.fit(X, y)
joblib.dump(model, "house_model.pkl")
print("Model trained and saved!")