#!/usr/bin/env python
# coding: utf-8

# In[2]:


import sys

dictionary = {'A':4.0, 'A-':3.66, 'B+':3.33, 'B':3.0, 'B-':2.66, 'C+':2.33, 'C':2.0, 'C-':1.66, 'D+':1.33, 'D':1.00, 'D-':.66, 'F':0.00}

letters = []
for i in range(1, 5):
  letters.append(sys.argv[i].upper())

total = 0
for letter in letters:
  total = total + dictionary[letter]

gpa = total / 4
gpa = "{0:.2f}".format(gpa)
print(f"My GPA is {gpa}")


# In[ ]:




