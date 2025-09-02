def dominator(A):
    size=0
    n=len(A)
    #calculate size of candidate
    for i in A:
        if size == 0:
            size+=1
            value=i
        else:
            if value!=i:
                size-=1
            else:
                size+=1
    candidate=-1
    print(size)
    if size>0:
        candidate=value
    count=0
    leader=-1
    for i in A:
        if i==candidate:
            count+=1
    if count>(n//2):
        leader = candidate
    return leader
A= [3,4,3,2,3,-1,3,3]
print(dominator(A))
