def get_semiprime(N,P,Q):
    is_prime = [True] * (N + 1)
    is_prime[0] = is_prime[1] = False
    
    for i in range(2, int(N ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, N + 1, i):
                is_prime[j] = False
    
    primes = [i for i in range(2, N + 1) if is_prime[i]]

    # Step 2: Compute semiprimes
    semiprime = [0] * (N + 1)
    
    for i in range(len(primes)):
        for j in range(i, len(primes)):  # Avoid duplicates
            prod = primes[i] * primes[j]
            if prod > N:
                break
            semiprime[prod] = 1  # Mark semiprimes

    # Step 3: Build prefix sum for semiprimes
    prefix_sum = [0] * (N + 1)
    for i in range(1, N + 1):
        prefix_sum[i] = prefix_sum[i - 1] + semiprime[i]

    # Step 4: Answer queries using prefix sum in O(1)
    result = []
    for i in range(len(P)):
        result.append(prefix_sum[Q[i]] - prefix_sum[P[i] - 1])

    return result

N = 26
P = [1, 4, 16]
Q = [26, 10, 20]

print(get_semiprime(N, P, Q))

