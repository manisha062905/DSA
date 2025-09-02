def longestPalindrome(s):
    res = ""
    for i in range(len(s)):
        temp = expandAroundCenter(s, i, i)
        if len(temp) > len(res):
            res = temp
        temp = expandAroundCenter(s, i, i+1)
        if len(temp) > len(res):
            res = temp
    return res

def expandAroundCenter(s, left, right):
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1
        right += 1
    return s[left+1:right]
