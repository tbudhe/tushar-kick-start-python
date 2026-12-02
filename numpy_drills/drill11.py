import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("dot:  ", np.dot(a, b))      # 1*4 + 2*5 + 3*6 -> one number
print("inner:", np.inner(a, b))    # for 1-D arrays, same as dot
print("outer:")
print(np.outer(a, b))              # every a times every b -> 3x3 table
print("cross:", np.cross(a, b))    # 3-D vector at right angles (HackerRank only)

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print("matrix dot:")
print(np.dot(A, B))                # matrix multiply, same as A @ B