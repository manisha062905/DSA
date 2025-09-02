
def fib(n):
    arr=[]
    a,b=0,1

    for _ in range(n):
        arr.append(a)
        a,b=b,a+b
    return arr

print(fib(10))

def dp_fib(n):
    dp=[0]*(n)
    dp[1]=1

    for i in range(2,n):
        dp[i]=dp[i-1]+dp[i-2]
    return dp

print(dp_fib(10))
