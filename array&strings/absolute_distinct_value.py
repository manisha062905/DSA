def get_dstinct(A):
    left,right=0,len(A)-1
    count=0
    last_abs=None

    while left<=right:

        left_abs=abs(A[left])
        right_abs=abs(A[right])

        if left_abs > right_abs:
            max_abs=left_abs
            left+=1
        elif right_abs>left_abs:
            max_abs=right_abs
            right-=1
        elif right_abs == left_abs:
            max_abs=left_abs
            left+=1
            right-=1
        
        if max_abs!=last_abs:
            last_abs=max_abs
            count+=1
    return count

print(get_dstinct([-5, -3, -1, 0, 3, 6]))  # Output: 5
print(get_dstinct([-7, -3, -3, -1, 0, 1, 3, 3, 7]))

        
        