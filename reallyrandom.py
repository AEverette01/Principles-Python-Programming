#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import numpy as np
import sys
size=int(sys.argv[1])
np.random.seed(42)
l=np.random.randint(0,10,size=size)*int(sys.argv[2])
ind=int(sys.argv[3])
if(ind<size):
        print("Your random value is "+str(l[ind]))
else:
        print("please enter index less than size of list")

