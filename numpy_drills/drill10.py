import numpy as np

arr = np.array([1, 3, 4, 7, 2, 5])

mask = arr > 3                 # True/False for every element
print("mask:", mask)

print("big:", arr[mask])       # keep only the True positions
print("count:", mask.sum())    # True counts as 1, False as 0
print("arr[(arr > 1) & (arr < 3)]",arr[(arr > 1) & (arr < 3)])
arr[arr > 3] = 3               # assign through a mask = cap every big value
print("capped:", arr)