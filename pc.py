# Vectorization practice

import numpy as np
import time

"""w = np.random.rand(1000000)
x = np.random.rand(1000000)


print("Non vectorized version")
z = 0
start = time.time()
for i in range(1000000):
    z += w[i]+x[i]
end = time.time()

print("z = {z} ------" + str(1000*(end-start)), end='\n')

print("vectorized version")
start = time.time()
z = np.dot(w,x)
end = time.time()



print("z = {z} ------" + str(1000*(end-start)))


A = np.array([[56.0, 0.0, 4.4, 68.0],
              [1.2,104.0, 52.0,8.0],
              [1.8, 135.0, 99.0, 0.9]])

print(A.shape)

cal = A.sum(axis=0)
print(cal)
print(cal.shape)

percentage = cal.reshape(1,4)
print(percentage)"""


for i in range(1,4):
    z[1]*i = w[1]*(x*i)+b[1]