def longest_substring(s):
    n=len(s)
    max_len=0
    for i in range(n):
        seen=set()
        for j in range(i,n):
            if s[j] in seen:
                break
            seen.add(s[j])
            max_len=max(max_len,j-i+1)
    return max_len
    
def optimized_longest_substring(s):
    charset=set()
    max_len=0
    left=0
    n=len(s)
    
    for right in range(n):
        while s[right] in charset:
            charset.remove(s[left])
            left+=1
        charset.add(s[right])
        max_len = max(max_len,right-left+1)
    return max_len
    
    
print(optimized_longest_substring('abcabcbb'))