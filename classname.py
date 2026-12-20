#!/usr/bin/env python
# coding: utf-8

# In[39]:


import sys
class Person:
    def __init__(self,n):
        self.name=n
    def hello(self):
        print("My name is",self.name,"and I am a",type(self).__name__)
n=len(sys.argv)
if n!=1:
    Greg=Person(sys.argv[1])
    Greg.hello()
else:
    print("Enter Your name as Command Line arguments")

n = Person(sys.argv[1])
print(n.__class__)


# In[ ]:




