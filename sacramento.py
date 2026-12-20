import numpy as np
import pandas as pd
import statsmodels.api as sm

sacramento = pd.read_csv("sacramento.csv")

X = sacramento[["beds", "sqft", "price"]]
Y = sacramento["baths"].apply(lambda x: 0 if x == 1 else 1)

X = sm.add_constant(X)

model = sm.Logit(Y, X).fit()
predictions = model.predict(X)

print_model = model.summary()
print(print_model)

print(mod.params.round(2))
print(mod.pvalues.round(2))
print('The smallest p-value is for sqft')
