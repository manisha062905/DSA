def power_of_two(n):
    # if n<=0:
    #     return False
    
    # while n%2==0:
    #     n//=2
    # return n==1
    return n>0 and ((n&(n-1)) == 0)

print(power_of_two(6))