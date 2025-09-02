def ladder(A,B):
    l=len(A)
    maxA=max(A)

    module=[1<<b for b in B]

    fib=[0]*(maxA+2)
    fib[1]=1

    for i in range(2,maxA+2):
        fib[i]=fib[i-1]+fib[i-2]
        print(fib)
        result=[fib[A[i]+1]%module[i] for i in range (l)]

    return result

A = [4, 4, 5, 5, 1]
B = [3, 2, 4, 3, 1]
print(ladder(A, B))
