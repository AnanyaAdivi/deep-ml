import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    a=np.asarray(a)
    b=np.asarray(b)
    if a.ndim!=2 or b.ndim!=2:
        return -1
    rows_a,col_a=a.shape
    rows_b,col_b=b.shape
    if col_a!=rows_b or rows_a==0 or col_b==0:
        return -1
    c=(a@b).tolist()


    return c