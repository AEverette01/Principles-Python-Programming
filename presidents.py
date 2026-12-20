#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# import pandas library for analysis
import sys
import pandas as pd
# read president_heights.csv file
df= pd.read_csv('president_heights.csv')

#slicing operation function
def slicing_heights(start,end,df):
    # take sliced height from your dataframe df
    heights=df[start:end]['height(cm)']
    # find average height
    average_height=heights.mean()
    # print the result
    print('The average height of presidents number',start,'to',end,'is',"{:.2f}".format(average_height))
    
# take start and end slice from user
start=int(sys.argv[1])
end=int(sys.argv[2])
# calling slicing heights function
slicing_heights(start,end,df)


# In[ ]:




