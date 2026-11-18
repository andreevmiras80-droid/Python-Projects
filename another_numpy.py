import numpy as np
X = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9],
              [10, 11, 12]])
xxx = X.mean(axis=1)
xxx.shape()
print((X.mean(axis=0)).shape)
print(xxx)