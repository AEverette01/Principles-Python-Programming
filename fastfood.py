import numpy as np
import pandas as pd
import statsmodels.api as sm

fastfood = pd.read_csv("fastfood.csv")

X = fastfood[["total_fat", "sat_fat", "cholesterol", "sodium"]]
Y = fastfood["calories"]

X = sm.add_constant(X)

model = sm.OLS(Y, X).fit()
predictions = model.predict(X)

print_model = model.summary()
print(print_model)

print(model.mse_total.round(2))
print(model.rsquared.round(2))
print(model.params.round(2))
print(model.pvalues.round(2))
