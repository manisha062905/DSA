
def longest_subsequence(S):
    max_len=0
    n=len(S)
    for i in range(n):
        seen=set()
        for j in range(i,n):
            if S[j] in seen:
                break
            seen.add(S[j])
            max_len=max(max_len,j-i+1)
    return max_len

print(longest_subsequence('abcabcbb'))


