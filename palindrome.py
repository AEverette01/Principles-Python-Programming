#!/usr/bin/env python
# coding: utf-8

# In[1]:


import sys


def palindrome_check(text):
    forward = ''
    reverse = ''
    for c in text:
        if c.isalnum():
            forward += c.lower()
            reverse = c.lower() + reverse
    if forward == reverse:
        print("It's a palindrome!")
    else:
        print("It's not a palindrome!")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Pass string to be checked as a command line argument!")
    else:
        palindrome_check(sys.argv[1])


# In[ ]:




