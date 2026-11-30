#!/usr/bin/env python
# coding: utf-8

# # Terminal and Jupyter Practice
# 
# ## Objective
# To understand Jupyter Notebook and compare Python execution time.
# 
# ## List Comprehension vs For Loop
# 
# This exercise compares two methods of creating a new list.

# In[1]:


numbers = list(range(10000))

print(numbers[:10])

get_ipython().run_line_magic('timeit', '[x * 2 for x in numbers]')

def multiply_using_loop(numbers):
    result = []

    for x in numbers:
        result.append(x * 2)

    return result

get_ipython().run_line_magic('timeit', 'multiply_using_loop(numbers)')


list_result = [x * 2 for x in numbers]

loop_result = multiply_using_loop(numbers)

print("List comprehension:", list_result[:10])
print("For loop:", loop_result[:10])

print("Both results are equal:", list_result == loop_result)

