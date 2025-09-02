import math 
def chocolate(N,M):
    return N // math.gcd(N,M)
print(chocolate(10, 4))  # Output: 5
print(chocolate(24, 18))

def prime_divisor(N):
    prime=set()
    d=2
    while d*d <= N:
        print("D",d)
        while N%d==0:
            prime.add(d)
            N//=d
            print("N",N)
        d+=1
    print(prime)
    if N>1:
        prime.add(N)
    return prime
def have_same_prime_divisors(n, m):
    print("N prime",prime_divisor(n))
    print("M prime",prime_divisor(m))
    return prime_divisor(n) == prime_divisor(m)

n = 15
m = 75
print(have_same_prime_divisors(n, m))

n = 10
m = 30
print(have_same_prime_divisors(n, m))
