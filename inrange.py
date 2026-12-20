#!/usr/bin/env python
# coding: utf-8

# In[5]:


import sys

# Getting  the argument and parsing it to the integer and storing it in x
x = int(sys.argv[1])
# Function to calculate  the list of numbers divisible  by
# a) x
# b) x+4
def inrange(x):
    result = []
    # Looping from 5000 to 8000
    for i in range(5000,8000):
        # If the i is divisible by x and x+4
        if i % x ==0 and i % (x +4)==0:
            # Add it to the result list
            result.append(i)
    # return the list
    return result

# Print the function output
print(inrange(x))


# In[ ]:




