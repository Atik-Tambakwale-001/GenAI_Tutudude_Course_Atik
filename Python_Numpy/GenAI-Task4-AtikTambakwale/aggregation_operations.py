import numpy as np

# create numpy array using array() method
data = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])

# print Created numpy 2D array 
print("Given 2D array:")
print(data)

# sum of row wise using 2D array using sum() with axis is 1 value
print("\nRow wise sum of 2D array:")
print(np.sum(data,axis=1))

# sum of column wise using 2D array using sum() with axis is 0 value
print("\nColumn wise sum of 2D array:")
print(np.sum(data,axis=0))

# find minimum value on 2D array using min() method
print("\nMinimum of 2D array:")
print(np.min(data))

# find maximum value on 2D array using max() method
print("\nmaximum of 2D array:")
print(np.max(data))

# calculated Overall mean value on 2D array using mean() method
print("\n OverAll Mean of 2D array:")
print(np.mean(data))