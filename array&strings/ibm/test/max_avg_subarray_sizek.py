# nums = [1,12,-5,-6,50,3], k = 4
# Subarrays of size 4:

# [1,12,-5,-6] → avg = 0.5

# [12,-5,-6,50] → avg = 12.75
# [-5,-6,50,3] → avg = 10.5


#brute_force
def max_avg_subarray(nums,k):
    max_avg=-1
    n=len(nums)

    for i in range(n-k+1):
        window_sum = sum(nums[i:i+k])
        max_avg=max(max_avg,window_sum/k)
    return max_avg


#optimized

def max_avg_sunarray_optimised(nums,k):
    n=len(nums)
    window_sum = sum(nums[:k])
    max_sum = window_sum

    for i in range(k,n):
        print(nums[i],'-----------',nums[i-k])
        window_sum += nums[i]-nums[i-k]
        max_sum=max(max_sum,window_sum)

    return max_sum/k
nums = [1,12,-5,-6,50,3]
k = 4

print(max_avg_subarray(nums,k))
print(max_avg_sunarray_optimised(nums,k))

