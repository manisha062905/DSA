class Solution:
	def twoSum(self, A: List[int], target: int) -> List[int]:
		#O(n2)
		# for i in range(len(A)):
		# 	for j in range(len(A)):
		# 		if A[i]+A[j] == target:
		# 			return [i,j]
		#O(n)
		# for i in range(len(A)):
		# 	check = target - A[i]
		# 	if check in A[1:]:
		# 		idx1 = A.index(check)
		# 		return [i,idx1]
		num_map = {}
		for i, num in enumerate(A):
			complement = target - num
			if complement in num_map:
				return [num_map[complement], i]
			num_map[num] = i