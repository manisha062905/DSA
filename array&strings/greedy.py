def max_non_overlapping_segment(A,B):
    if not A or not B:
        return 0
    n=len(A)
    count=1
    last_end=B[0]

    for i in range(1,n):
        if A[i]>last_end:
            count+=1
            last_end=B[i]
    return count

A = [1, 3, 7, 9, 9]
B = [5, 6, 8, 9, 10]
print(max_non_overlapping_segment(A, B))


class Solution:
    def solution(self, K, A):
        n = len(A)
        count = 0
        current_length = 0

        # Iterate through the array A
        for i in range(n):
            current_length += A[i]  # Combine adjacent ropes

            # If the combined rope length is greater than or equal to K
            if current_length >= K:
                count += 1  # Count this new rope
                current_length = 0  # Reset to start a new rope

        return count
A = [1, 2, 3, 4, 1, 1, 3]
K = 5
# A = [1, 2, 3, 4, 5]
# K = 5
solution = Solution()
print(solution.solution(K, A))


# Example usage:
# A = [1, 2, 3, 4, 5]
# K = 7
# print(max_ropes_greater_than_K(A, K))  # Output: 2


# A = [1, 2, 3, 4, 1,1,3]
# K = 5
# print(max_ropes_greater_than_K(A, K))