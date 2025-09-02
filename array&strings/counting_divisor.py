def get_factors(n):
    factors=set()
    for i in range(1,int(n**0.5)+1):
        if n%i==0:
            factors.add(i)
            factors.add(n//i)
    return sorted(factors)

print(get_factors(24))

def min_perimeter_rectangle(n):
    min_peri=float('inf')
    for i in range(1,int(n**0.5)+1):
        if n%i==0:
            b=n//i
            peri=2*(i+b)
            min_peri=min(min_peri,peri)

    return min_peri

print(min_perimeter_rectangle(30))


        