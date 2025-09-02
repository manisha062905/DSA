def kth_largest(arr,k):
    arr.sort(reverse=True)
    return arr[k-1]

print(kth_largest([3, 2, 1, 5, 6, 4],2))