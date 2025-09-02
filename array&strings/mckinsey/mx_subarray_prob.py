def max_subarray(arr):
    current_max=arr[0]
    max_total=arr[0]
    for i in arr[1:]:
        current_max=max(current_max+i,i)
        max_total = max(max_total,current_max)
    return max_total

print(max_subarray([-3, -2, -1, -5]))