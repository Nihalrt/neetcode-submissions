class Solution:
    def tribonacci(self, n: int) -> int:
        memo = {}

        def ways(step):
            if step==2:
                return step-1
            if step==0 or step==1:
                return step
            
            if step in memo:
                return memo[step]
            
            memo[step] = ways(step-1) + ways(step-2) + ways(step-3)

            return memo[step]
        
        return ways(n)
        

        