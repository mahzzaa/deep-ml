def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    a_column = len(a[0])
    b_row = len(b)

    if a_column != b_row:
        return -1
    
    c = [[0] * len(b[0]) for _ in range(len(a))]
     
    for i in range(len(a)):
        for j in range(len(b[0])):
            c[i][j] = sum(a[i][k] * b[k][j] for k in range(a_column))

    return c