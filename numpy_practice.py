import numpy as np
first = np.ones((4, 3)).sum(axis=0)
second = np.ones((4, 3)) + np.ones(3)
print(first)
print(second)
w = np.array([10, 20, 30, 40]) #нужно привести в нужную форму для w{i} 
w = w.reshape(-1, 1)
M = np.ones((4, 3))
final_result = M + w
print(final_result.shape)