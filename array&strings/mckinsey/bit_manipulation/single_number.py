def get_single(arr):
    res=0
    for i in arr:
        res^=i
    
    return res

print(get_single([4, 1, 2, 1, 2]))