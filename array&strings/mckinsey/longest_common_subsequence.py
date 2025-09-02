def lcs(S1,S2):

    m,n=len(S1),len(S2)
    dp =[[0]*(n+1) for _ in range(m+1)]
    for i in range(m):
        for j in range(n):
            if S1[i] == S2[j]:
                dp[i+1][j+1]=1+dp[i][j]
            else:
                dp[i+1][j+1]=max(dp[i][j+1],dp[i+1][j])
    return dp[m][n]

text1 = "abcde"
text2 = "ace"
print(lcs(text1, text2))