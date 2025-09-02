
from collections import deque
def generate_fibonacci(n):
    fib=[1,2]
    while fib[-1]+fib[-2]<=n:
        fib.append(fib[-1]+fib[-2])
    return fib[::-1]

def frog_jump(A):
    n=len(A)
    series=generate_fibonacci(n+1)
    print(series)

    queue=deque([(-1,0)])
    visited=set([-1])

    while queue:
        pos,jump = queue.popleft()
        print(pos,'-------',jump,'------',visited)

        for j in series:
            next = pos+j
            print(next)
            if next == n:
                return jump+1
            if 0<=next<n and A[next]==1 and next not in visited:
                print("A pos",A[next])
                queue.append((next,jump+1))
                visited.add(next)
    return -1

A = [0,0,0, 1, 1, 0, 1, 0, 0,0,0]
print(frog_jump(A))

