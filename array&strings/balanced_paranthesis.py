class Solution:
	def isBalancedParentheses(self, s: str) -> bool:
# 		count = 0
# 		for i in s:
# 			print(i)
# 			if i in ['(','[','{']:
# 				count=count+1
				
# 			else:
# 				count=count-1
# 			print(count)
# 		if count == 0:
# 			return 1
# 		else:
# 			return 0
		# Optimised
		matching_paranthesis = { ')':'(','}':'{',']':'['}
		stack = []
		for i in s:
			if i in matching_paranthesis.values():
				stack.append(i)
			elif i in matching_paranthesis.keys():
				if not stack or matching_paranthesis[i] != stack[-1]:
					return 0
				stack.pop()
		if len(stack) == 0:
			return 1
		else:
			return 0
output=Solution()
print(output.isBalancedParentheses('{[())]}'))
		


