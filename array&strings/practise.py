# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
print("Try programiz.pro")

def get_longest_zero(n):
    binary=bin(n)[2:]
    data = binary.split('1')
    print(binary)
    data.sort(key=len,reverse=True)
    return data[0]
    
print(get_longest_zero(104))


def rotate_array(A, K):
    N = len(A)
    K = K % N  # Only need to rotate K % N times
    return A[-K:] + A[:-K]  # The last K elements come to the front

# Example usage:
A = [3, 8, 9, 7, 6]
K = 3
rotated_A = rotate_array(A, K)
print(rotated_A) 


def oddoccurances(n):
    result=0
    for data in n:
        result=result^data
    return result
print(oddoccurances([1,9,1,7,9,5,7]))

import math
def frog_jump(x,y,d):
    return math.ceil((y-x)/d)
    # jump=0
    # while y>x:
    #     x+=d
    #     # y-=d
    #     jump+=1
    # return jump

print(frog_jump(10,85,30))

def miss_num(arr):
    n=len(arr)+1
    return ((n*(n+1))//2) - sum(arr)
    
print(miss_num([1,2,3,5,6]))

def tape_equi(A):
    left=0
    total_sum=sum(A)
    min_diff=float('inf')
    print(min_diff)
    for i in A:
        left+=i
        right=total_sum-left
        diff=abs(left-right)
        min_diff=min(diff,min_diff)
    return min_diff
print(tape_equi([3,1,2,4,3]))

def frog_crossing_time(A,x):
    result=set()
    for time, position in enumerate(A):
        if 1<=position<=x:
            result.add(position)
        if len(result)==x:
            return time
print(frog_crossing_time([1, 3, 1, 4, 2, 3, 5, 4],5))

def is_permutation(A):
    n=len(A)
    expect_set=set(range(1,n+1))
    return 1 if set(A)==expect_set else 0
print(is_permutation([1,2,3,4]))

def max_counter(x,A):
    counter=[0]*x
    max_counter=0
    current_max=0
    for i in A:
        if 1<=i <= x:
            if counter[i-1]<max_counter:
                counter[i-1]=max_counter
            counter[i-1]+=1
            current_max=max(current_max,counter[i-1])
        else:
            max_counter=current_max
    for i in range(x):
        if counter[i]<max_counter:
            counter[i]=max_counter
    return counter
print(max_counter(5,[3, 4, 4, 6, 1, 4, 4]))

def smallest_missing_positive(A):
    data = set(x for x in A if x>0)
    smallest = 1
    while smallest in data:
        smallest += 1
    return smallest

A = [1, 3, 6, 4, 1, 2]
print(smallest_missing_positive(A))


def passing_car(A):
    east_count=0
    pass_count=0
    for car in A:
        if car==0:
            east_count+=1
        else:
            pass_count+=east_count
            if pass_count>1000000000:
                return -1
    return pass_count
print(passing_car([0,1,0,1,1]))

def count_div(a,b,k):
    if a%k==0:
        first=a
    else:
        first=a+(k-a%k)
    if b%k==0:
        last=b
    else:
        last=b-(b%k)
    return (last-first)//k+1
    # count=0
    # for i in range(a,b):
    #     if i%k==0:
    #         count+=1
    # return count
print(count_div(6,11,2))   

def get_genomicRange(s,p,q):
    n=len(s)
    m=len(p)
    
    A=[0]*(n+1)
    C=[0]*(n+1)
    G=[0]*(n+1)
    for i in range(n):
        A[i+1]=A[i]+(1 if s[i]=='A' else 0)
        C[i+1]=C[i]+(1 if s[i]=='C' else 0)
        G[i+1]=G[i]+(1 if s[i]=='G' else 0)
    print(A)
    print(C)
    print(G)
    result=[]
    for j in range(m):
        start,end=p[j],q[j]+1
        
        if A[end]-A[start]>0:
            result.append(1)
        elif C[end]-C[start]>0:
            result.append(2)
        elif G[end]-G[start]>0:
            result.append(3)
        else:
            result.append(4)
    return result
S = "CAGCCTA"
P = [2, 5, 0]
Q = [4, 5, 6]
print(get_genomicRange(S,P,Q))


def min_avg(a):
    n=len(a)
    min_val=float('inf')
    min_ind=0
    for i in range(n-1):
        
        avg2=(a[i]+a[i+1])/2
        if avg2<min_val:
            min_val=avg2
            min_ind=i
        
        if i>(n-2):
            avg3=(a[i]+a[i+1]+a[i+2])/3
            if avg3 < min_val:
                min_val=avg3
                min_ind=i
    return min_ind

print(min_avg([4, 2, 2, 5, 1, 5, 8]))

def distinct_val(A):
    return len(set(A))
print(distinct_val([2, 1, 1, 2, 3, 1]))

def max_product_of_triplet(A):
    A.sort()
    return max(A[-1]*A[-2]*A[-3],A[0]*A[1]*A[-1])

A = [-10, -10, 1, 3, 2]
print(max_product_of_triplet(A))

def is_triangular(A):
    if len(A)<3:
        return 0
    
    A.sort()
    for i in range(len(A)-2):
        if A[i]+A[i+1]>A[i+2]:
            return 1
    return 0
print(is_triangular([10, 2, 5, 1, 8, 20]))
print(is_triangular([10, 50, 5, 1]))
            
            
    
    
    
            
        