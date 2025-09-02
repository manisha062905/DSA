def coin_change_combinations(coins,amount):
    dp = [0]*(amount+1)
    dp[0]=1
    for c in coins:
        for i in range(c,amount+1):
            dp[i]+=dp[i-c]
    return dp[amount]

print(coin_change_combinations([1,2,5], 5))


def coin_change_min(coins,amount):
    dp=[float("inf")]*(amount+1)
    dp[0]=0

    for i in range(1,amount+1):
        for c in coins:
            if i-c>=0:
                dp[i]=min(dp[i],dp[i-c]+1)
    return dp[amount] if dp[amount]!=float("inf") else -1

print(coin_change_min([1,2,5], 11))

