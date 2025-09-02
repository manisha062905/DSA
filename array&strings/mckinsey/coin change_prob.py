def coin_change(coins,amount):
    dp=[float('inf')]*(amount+1)
    dp[0]=0
    for coin in coins:
        for x in range(coin,amount+1):
            dp[x]=min(dp[x],dp[x-coin]+1)
            print(dp)
    return dp[amount] if dp[amount]!=float('inf') else -1


def brute_coin_change(coins,amount):
    if amount==0:
        return amount
    if amount < 0:
        return float('inf')
    
    mmin_coin=float('inf')
    for coin in coins:
        # print(amount)
        res = brute_coin_change(coins,amount-coin)
        # print(res)
        if res!=float('inf'):
            mmin_coin=min(mmin_coin,res+1)
            print(coin,'---------------------------',amount,'-------------',mmin_coin)
    return mmin_coin


def b_coin_change(coins,amount):
    result=brute_coin_change(coins,amount)
    return result if result!=float('inf') else -1

coins = [1, 2, 5]
amount = 11
print(coin_change(coins, amount))
print(b_coin_change(coins, amount))