import numpy as np

# create new numpy array using .array()
marks = np.array([78,85,90,66,72,88,95,60])

# sorting marks numpy array using .sort() method
sorted_marks  = np.sort(marks)
print(f"Sorted mark array: \n {sorted_marks}")

# calculate percentile of 25,50,75 on marks numpy array
print(f"25th percentile of marks numpy array: {np.percentile(sorted_marks, 25)}")
print(f"50th percentile of marks numpy array: {np.percentile(sorted_marks, 50)}")
print(f"75th percentile of marks numpy array: {np.percentile(sorted_marks, 75)}")

mean_val = np.mean(sorted_marks)
above_avg_count = np.sum(sorted_marks > mean_val)
print("Students scoring above average: ", np.sum(sorted_marks > mean_val))