def get_triangle_count(A):
    A.sort()
    n = len(A)
    res=0

    for x in range(n-2):
        z=x+2
        for y in range(x+1,n-1):
            while (z<n and A[x]+A[y]>A[z]):
                z+=1
            # res+=1
            res+=z-y-1
    return res
A = [10, 2, 5, 1, 8, 12]
print(get_triangle_count(A))
