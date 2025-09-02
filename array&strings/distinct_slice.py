def get_dstinct_silce(M,A):
    n=len(A)
    seen=set()
    count=0
    left=0

    for right in range(n):
        while A[right] in seen:
            seen.remove(A[left])
            left+=1
        seen.add(A[right])
        count+=(right-left+1)
    return count

print(get_dstinct_silce(6,[3, 4, 5, 5, 2]))
