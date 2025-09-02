
def two_sum(arr,target):
    for i in arr:
        remain = target - i
        if remain in arr:
            return True
        
    return False

def optimize_two_sum(arr,target):
    seen={}
    for i in arr:
        print(seen)
        compliment=target-i
        if compliment in seen:
            return True
        seen[i] = True
    return False

print(optimize_two_sum([1,2,3,5,6,7],9))
