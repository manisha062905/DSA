def all_duplicattes(arr):
    seen={}
    for i in arr:
        if i not in seen:
            seen[i]=1
        else:
            seen[i]+=1
    dup=[]
    for key,val in seen.items():
        if val>1:
            dup.append(key)
    return dup

print(all_duplicattes([1, 2, 3, 2, 3, 4, 5, 6, 3]))

