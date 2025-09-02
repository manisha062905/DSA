
arr=[0,2,3,4,5,2,1,0]

def check_increasing(arr):
    for i in range(0,len(arr)-1):
        if arr[i]>=arr[i+1]:
            return False
    return True
        
def check_decreasing(arr):
    for i in range(0,len(arr)-1):
        if arr[i]<=arr[i+1]:
            return False
    return True

def check_mountain_array(arr):
    max_value=max(arr)
    if len(arr) <3 or arr.count(max_value)>1:
        return 'InValid Mountain'
    max_idx=arr.index(max_value)
    left_arr = arr[:max_idx]
    right_arr = arr[max_idx:]

    check_increase = check_increasing(left_arr)
    check_decrease = check_decreasing(right_arr)
    if check_increase and check_decrease:
        return "Valid Mountain"
    else:
        return "InValid Mountain"
    
arr=[5,3,2,1,2,3,4]
print(check_mountain_array(arr))