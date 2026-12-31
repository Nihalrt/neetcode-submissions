class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = {}
        n = len(cost)

        def ways_cost(step):
            if step==0 or step==1:
                return cost[step]
            
            if step in memo:
                return memo[step]
            
            memo[step] = min(ways_cost(step-1), ways_cost(step-2)) + cost[step]
            return memo[step]
        
        return min(ways_cost(n-1), ways_cost(n-2))

        