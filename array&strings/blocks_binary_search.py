def min_large_sum(K,M,A):
    def can_divide(max_block):
        count,currentnum=1,0
        for num in A:
            if currentnum+num > max_block:
                currentnum=num
                count+=1
                if count>K:
                    return False
            else:
                currentnum+=num
        return True
    
    left,right=max(A),sum(A)
    res=right
    while left<=right:
        mid=(left+right)//2
        if can_divide(mid):
            res=mid
            right=mid-1
        else:
            left=mid+1
    return res

A = [2, 1, 5, 1, 2, 2, 2]
K, M = 3, 5
print(min_large_sum(K, M, A))
