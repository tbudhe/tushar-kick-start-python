import numpy as np

arr = np.array([[1, 2], [3, 4]])

print("mean axis=1:", np.mean(arr, axis=1))
print("var axis=0: ", np.var(arr, axis=0))
print("by hand:    ", np.sqrt(np.mean((arr - np.mean(arr)) ** 2))) 
# 5 -> 1+2+3+4/4 -> 2.5
# 1-2.5 -> 1.5**2 -> 2.25
# 2-2.5 -> 0.5**2 -> 0.25
# 3-2.5 -> 0.5**2 -> 0.25
# 4-2.5 -> 0.5**2 -> 2.25
# Sum is 5.00
print("std (all):  ", np.std(arr))
# Sum is 5.00 
print("std sample: ", np.std(arr, ddof=0))
#  5%4