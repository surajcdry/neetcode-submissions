class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        maxOnes = 0
        l, temp = 0, 0

        for r in range(len(nums)):
            if nums[r] != 1:
                temp += 1
            if temp >= k:
                while temp > k:
                    if nums[l] != 1:
                        temp -= 1
                    l += 1
            maxOnes = max(maxOnes, r - l + 1)
        
        return maxOnes