#!/usr/bin/env python
# coding: utf-8

# In[1]:


print("hello")


# # Markdown Learning
# 

# In[2]:


numbers = list(range(1000))
get_ipython().run_line_magic('timeit', 'sum(numbers)')


# 

# In[5]:


get_ipython().run_cell_magic('timeit', '', 'numbers = list(range(1000))\ntotal = 0\nfor n in numbers:\n    total += n\n')

