import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6]])
row = np.array([10, 20, 30])        # one value per COLUMN
col = np.array([[1],
                [10]])              # one value per ROW

print(arr.shape, row.shape, col.shape)
print(arr + row)                    # row is added to EVERY row
print(arr * col)                    # row 0 times 1, row 1 times 10