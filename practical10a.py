import numpy as np
A=np.array([[1,4,5],
    [4,7,9],
    [4,9,3]])

B=np.array([[2,4,5],
            [4,7,3],
            [3,5,6]])

print("addition:",A+B)
print("subtraction:",A-B)
print("multiplication",np.dot(A,B))
print("shape of A",A.shape)
print("shape of B",B.shape)
print("dimension of A:",A.ndim)
print("dimension of B:",B.ndim)
print("rank of A:",np.linalg.matrix_rank(A))
print("rank of B:",np.linalg.matrix_rank(B))
print("datatype of A:",A.dtype)
print("datatype of B:",B.dtype)
   
   
   
   