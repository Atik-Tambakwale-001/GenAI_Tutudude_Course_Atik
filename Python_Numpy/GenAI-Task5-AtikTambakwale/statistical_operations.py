import numpy as np
# create new numpy array using .array()
marks = np.array([78,85,90,66,72,88,95,60])

# print new numpy array
print("Given Marks Numpy Array:")
print(marks)

# calculated mean of marks numpy array using mean()
print(f"\nMean of marks on numpy array: {np.mean(marks)}")

# find median of marks numpy array using median()
print(f"Median of marks on numpy array: {np.median(marks)}")

# find out variance marks on numpy array using var()
print(f"Variance of marks on numpy array: {np.var(marks)}")

# find minimum and maximum of marks numpy array using min() and max()
minimum_val = np.min(marks)
maximum_val = np.max(marks)
print(f"Minimum of marks on numpy array: {minimum_val}\nMaximum of marks on numpy array: {maximum_val}")

# substract maximum value and minimum value of marks and arange() method 
range_arr = np.arange(maximum_val-minimum_val)
print("Range (max-min) of marks on numpy array:")
print(range_arr)