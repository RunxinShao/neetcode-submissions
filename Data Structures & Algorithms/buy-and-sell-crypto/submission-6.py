class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = [[0]*2 for _ in range(len(prices))]
        dp[0][0] = -prices[0]
        dp[0][1] = 0
        for i in range(1,len(prices)):
            dp[i][0] = max(dp[i-1][0],-prices[i]) #当天持有股票的最大利润，包括买入这个股票或者持有之前的
            dp[i][1] = max(dp[i-1][1],prices[i] + dp[i][0])#当天不持有股票的最大利润，包括当天卖出和之前就已经卖出
        return dp[len(prices)-1][1]



            
