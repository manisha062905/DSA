# How many distinct numbers occur more than once in the list?”
nums = [1, 2, 3, 4, 1, 1, 5, 5, 5]
# print(unique_duplicate_count(nums))  # Output: 3

# collections.Counter in Python is basically a specialized dictionary for counting hashable objects.

# Counter([1, 2, 2, 3])  →  {2: 2, 1: 1, 3: 1}
# Where:

# Keys → the unique items

# Values → the number of times each item appears
from collections import Counter
def unique_duplicate_count(nums):
    freq=Counter(nums)
    print(freq)
    return sum(1 for count in freq.values() if count>1)
print(unique_duplicate_count(nums))
    