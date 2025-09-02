def count_non_divisors(A):
    N = len(A)
    max_A = max(A)  # Find the max element for optimization
    
    # Step 1: Count occurrences of each number in A
    count = [0] * (max_A + 1)
    for num in A:
        count[num] += 1  # Count how many times each number appears

    # Step 2: Compute number of divisors for each element
    divisors = [0] * (max_A + 1)
    for i in range(1, max_A + 1):  # Check all numbers up to max_A
        for j in range(i, max_A + 1, i):  # Find multiples of i
            divisors[j] += count[i]  # Add count of numbers that are divisors
    
    # Step 3: Compute non-divisors count
    result = []
    for num in A:
        result.append(N - divisors[num])  # Total elements - count of divisors

    return result

print(count_non_divisors([3, 1, 2, 3, 6]))
