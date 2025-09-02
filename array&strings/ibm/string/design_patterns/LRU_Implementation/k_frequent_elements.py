from collections import Counter
import heapq

def topKFrequent(nums, k):
    count = Counter(nums)
    print("Count",count)
    return heapq.nlargest(k, count.keys(), key=count.get)

arr=[1,5,1,1,2,2,1,2,3,4,5,4,5,5,4]
print(topKFrequent(arr,5))