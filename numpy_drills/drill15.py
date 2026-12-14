import numpy as np
v = np.array([3, 4])
length = np.linalg.norm(v)
print("norm:", length)
unit = v / length
print("unit:", unit)
print("unit norm:", np.linalg.norm(unit))
query = np.array([1, 2, 3])
doc = np.array([2, 4, 6])
q_unit = query / np.linalg.norm(query)
d_unit = doc / np.linalg.norm(doc)
print("cos via dot:", round(np.dot(q_unit, d_unit), 3))