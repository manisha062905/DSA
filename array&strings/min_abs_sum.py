def get_min_abs_sum(A):
    # min_sum=float('inf')
    # n=len(A)


    # for i in range(n):
    #     for j in range(i,n):
    #         sum=abs(A[i]+A[j])
    #         min_sum=min(min_sum,sum)
    # return min_sum

    #Optimized
    A.sort()
    min_sum=float('inf')
    n=len(A)
    left,right = 0,n-1

    while left<right:
        sum=abs(A[left]+A[right])
        min_sum=min(min_sum,sum)

        if A[left]+A[right]<0:
            left+=1
        else:
            right-=1
    return min_sum

print(get_min_abs_sum([1,4,-3]))
