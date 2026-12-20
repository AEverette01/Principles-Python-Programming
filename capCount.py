#!/usr/bin/env python
# coding: utf-8

# In[1]:


import sys

#Function to count capital
def capCount(string):
	
    capCount = 0
    sum = 0
	#for gettng one by one input string 
    for i in range(len(string)):
        if ord(string[i]) >= 65 and ord(string[i]) <= 90:
            capCount += 1
            sum += i
    print(capCount)
    print(sum)


if __name__ == "__main__":
	# Arguments running from command line except file name 
	argv = sys.argv[1:]
	for line in argv:
		capCount(line)
		exit(0)


# In[ ]:





# In[ ]:




