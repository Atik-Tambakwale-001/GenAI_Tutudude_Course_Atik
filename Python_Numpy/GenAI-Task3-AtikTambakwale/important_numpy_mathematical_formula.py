import numpy as np

# create numpy array using array() method with list
values = np.array([2,4,6,8,10])

# print created numpy array
print("Given array values:")
print(values)

# print numpy mathematical formulas
# using sqrt(), exp(), log(),sum() and cumsum() methods with numpy array
print("\n Square root of each elements:")
print(np.sqrt(values))

print("\n Exponential of each elements:")
print(np.exp(values))

print("\n Natural Logarithm of each elements:")
print(np.log(values))

print(f"\n Sum of all elements:{np.sum(values)}")

print("\n Cumulative sum of elements")
print(np.cumsum(values))