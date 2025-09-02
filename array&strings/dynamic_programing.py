def snake_ladder(A):
    n=len(A)
    dp=[-float('inf')]*n
    dp[0]=A[0]

    for i in range(1,n):
        max_prev = max(dp[max(0,i-6):i])
        dp[i]=A[i]+max_prev
    return dp[n-1]

print(snake_ladder([1, -2, 0, 9, -1, -2, 4, 5, -3, 2]))

def min_partition_value(A):
    total=sum(A)
    target=total//2
    possible={0}

    for num in A:
        new_poss = set(possible)
        for p in possible:
            new_poss.add(p+num)
        possible=new_poss
    best_s1= max([x for x in possible if x<=target])

    return abs(total-(2*best_s1))

A = [3, 1, 4, 2, 2]
print(min_partition_value(A))
A = [1,5,2,-2]
print(min_partition_value(A))