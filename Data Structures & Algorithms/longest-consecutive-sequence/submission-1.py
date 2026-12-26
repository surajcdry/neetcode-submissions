class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ans = 0
        nums = set(nums)

        for n in nums:
            if (n - 1) not in nums:
                curr_run = 1
                after = n + 1
                while after in nums:
                    curr_run += 1
                    after += 1
                ans = max(ans, curr_run)
        
        return ans
