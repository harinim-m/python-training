#!/usr/bin/env python
# coding: utf-8
#type: ignore

# In[6]:


get_ipython().run_line_magic('timeit', '[x * x for x in range(1000)]')


# In[1]:


get_ipython().run_cell_magic('timeit', '', 'result =[]\nfor x in range(1000):\n    result.append(x*x)\n')


# ## Notebook or .py file?
# 1. Use a notebook to explore data and try ideas.
# 2. Use a notebook to show code, charts and notes together.
# 3. Use a .py file for reusable or scheduled programs.
# 4. Use a .py file for clean Git history, testing and debugging.

# # Task3
# ## list comprehension vs for loop
# 
