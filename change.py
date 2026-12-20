#!/usr/bin/env python
# coding: utf-8

# In[ ]:


##Import argv from sys
from sys import argv 
##This is total_value() function,it takes 5 integer type variables as parameters
def total_value(dollars,quarters,dimes,nickels,pennies):
    ##total_amount variable will store the final result,
    ##1 dollar bill=1.00, thats why mutiply dollars with 1.00
    ##1 quarter=0.25 dollar,that's why multiply quarters with 0.25
    ##1 dime=0.10 dollar,so,multiply dimes with 0.10
    ##1 nickel=0.05 dollar,so multiply nickels with 0.05
    ##1 penny=0.01 dollar,multiply pennies with 0.01
    ##Then add all of these and store that in total_amount variable
    total_amount=(dollars*1.0)+(quarters*0.25)+(dimes*0.10)+(nickels*0.05)+(pennies*0.01)
    ##Now,print the result
    print("The total value of your change is $"+str(total_amount))


##Take 4 integers as command line arguments then call total_value() function for those 4 integers
total_value(int(argv[1]),int(argv[2]),int(argv[3]),int(argv[4]),int(argv[5]))

