#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import pandas as pd
import numpy as np
import statsmodels.api as sm
gm = pd.read_csv('german_credit_data.csv')
gm.rename(columns = {'Credit amount':'creditamount'}, inplace = True)
gm

X = gm[['Age','Duration']] # here we have 2 variables for the multiple linear regression. If you just want to use one variable for simple linear regression, then use X = df['Interest_Rate'] for example
Y = gm['creditamount']

X = sm.add_constant(X) # adding a constant

model = sm.OLS(Y, X).fit()
predictions = model.predict(X)

print_model = model.summary()
print(print_model)

print(model.params.round(2))
print(model.rsquared.round(2))

