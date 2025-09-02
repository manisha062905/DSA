def max_profit(A):
    if not A:
        return 0
    min_price=float('inf')
    max_profit=0

    for price in A:
        min_price = min(price,min_price)
        max_profit = max(max_profit,price-min_price)
    return max_profit

print(max_profit([231, 210, 215, 240, 260, 230]))
print(max_profit([10, 9, 8, 7, 6]))

def max_subarray_sum(A):
    if not A:
        return 0
    current_max =global_max=A[0]
    for i in A[1:]:
        current_max=max(current_max+i,i)
        global_max=max(global_max,current_max)
    return global_max
A = [3, -2, 5, -1]
print(max_subarray_sum(A))  # Output: 6

B = [-3, -2, -1, -5]
print(max_subarray_sum(B))  # Output: -1

def max_double_slice(A):
    n=len(A)

    max_left = [0]*n
    for i in range(1,n-1):
        max_left[i]=max(0,max_left[i-1]+A[i])
    max_right= [0]*n
    for i in range(n-2,0,-1):
        max_right[i]=max(0,max_right[i+1]+A[i])

    max_total=0
    for y in range(1,n-1):
        max_total=max(max_total,max_right[y+1]+max_left[y-1])
    return max_total

A = [3, 2, 6, -1, 4, 5, -1, 2]
print(max_double_slice(A))