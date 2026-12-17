import numpy as np

# create numpy 1D array using arange() method
arr1 = np.arange(1,11);

# create numpy 2D array using arrange() method with range from 1 to 10
# reshape() method with 3 rows and 3 columns
arr2 = np.arange(1,10).reshape(3,3)

# direct define numpy array using array() method with list
new_arr = np.array([10,20,30,40,50])

# print 1D array elements
print("1D Array:")
print(arr1)

# print 2D array elements
print("\n2D Array:")
print(arr2)

# print new created numpy array
print("\ncreate array using numpy package:")
print(new_arr)

# print each arrays shape using shape keyword
print("\nShape of each arrays:")
print(f"1D Array Shape : {arr1.shape}")
print(f"2D Array Shape : {arr2.shape}")
print(f"create new Array using numpy array Shape : {new_arr.shape}")

# print each arrays Data Type using dtype keyword
print("\nData type of each arrays:")
print(f"1D Array Shape : {arr1.dtype}")
print(f"2D Array Shape : {arr2.dtype}")
print(f"create new Array using numpy array Shape : {new_arr.dtype}")