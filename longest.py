#!/usr/bin/env python
# coding: utf-8

# In[1]:


import sys

#this is the function which returns the longest word in the string

def longest_w(string):
    
    #here len_of_longest_word is the lenth of the longest word.
    #initially take an empty string as an longest word.
    #take the lenth of the longest word is zero.
    
    len_of_longest_word=0;
    longest_word=""

    #here the split() will split the string into words
    #the return type of split is list so here 'a' is list of words
    
    a=string.split()

    for word in a:
    # here we are comparing each word with the longest word.
    #if the word is longest_word then the word and the length of the word will be stored in
    #longest_word, len_of_longest_word.
        
        if len(word)>len_of_longest_word:
            len_of_longest_word=len(word);
            longest_word=word

    # the word to be printed should be in lowercase so lower() method used to
    #convert the string to lowercase
    
    return longest_word.lower()

# here sys.argv is list sys.argv[0] contains program name
# sys.argv[1] has the string entered in command
word=longest_w(str(sys.argv[1]))
print("The longest word is", word)


# In[ ]:




