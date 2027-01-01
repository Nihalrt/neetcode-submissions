class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}

        def possible_ways(h_num):
            if h_num >= len(nums):
                return 0
            if h_num in memo:
                return memo[h_num]
            
            rob_current = nums[h_num] + possible_ways(h_num+2)
            skip_current = possible_ways(h_num+1)
            memo[h_num] = max(rob_current, skip_current)
            return memo[h_num]

        return possible_ways(0)



            


        