import numpy as np
import time

def multlist(a,b):
    result = float()
    for i in range(len(a)):
        result += a[i] * b[i]
    
    return result

def my_matmul(a, b):
    result_matrix = []
    mlen = len(a)
    for i in range(mlen):
        cRow = a[i]
        rRow = []
        for j in range(mlen):
            cCol = []
            for row in range(mlen):
                cCol.append(b[row][j])
            
            result = multlist(cRow, cCol)
            rRow.append(result)

        result_matrix.append(rRow)
    
    return result_matrix

a = np.random.random((200,200))
b = np.random.random((200,200))

mystart = time.perf_counter()
z = my_matmul(a, b)
myend = time.perf_counter()

npstart = time.perf_counter()
x = my_matmul(a, b)
npend = time.perf_counter()

print(z,'=============================', x)
print(f"My time: {myend - mystart: .6f} seconds\nNumPy time: {npend - npstart: .6f} seconds")