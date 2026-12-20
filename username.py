#!/usr/bin/env python
# coding: utf-8

# In[1]:


import sys
def createUserName(first,last):
    s = ""
    s=s+ first[0]
    s=s+last[len(last)-7:len(last)]
    s = s.lower()
    s = s + ""+str(len(first+last))
    return s
# getting the first name and last name from command line args
first=sys.argv[1]
last=sys.argv[2]
# Calling the function
username = createUserName(first,last)
# Displaying the username
print("Your username is",username)


# In[ ]:




