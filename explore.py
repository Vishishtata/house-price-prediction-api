from sklearn.datasets import fetch_california_housing
import pandas as pd

data = fetch_california_housing()

df = pd.DataFrame(data.data, column=data.feature_names) # data.data shores all the data without column name
# data.target....categorical data in numericform
df['Price'] = data.target