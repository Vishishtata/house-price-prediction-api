from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor # model used to predict a number
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score # measure the accuracy of the model mean_absolute error...calculates the error....r2_score tells us how well our model is performing
import pandas as pd
import joblib

print("loading datasets...")
data = fetch_california_housing()
X = pd.DataFrame(data.data, columns=data.feature_names) 
y = data.target

print(f"total records: {X.shape[0]}")
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2, random_state=42)

# training the model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
) # created an object named model
model.fit(X_train, y_train) # fit function.....

y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test,y_pred)
r2 = r2_score(y_test, y_pred)

print(f"average error: ${mae * 100000:,.0f}")
joblib.dump(model, "house_model.joblib")
joblib.dump(list(X.columns), "house_features.joblib")
