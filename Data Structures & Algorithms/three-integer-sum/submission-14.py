class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()
        length = len(nums)

        for curr in range(length - 2):
            if curr > 0 and nums[curr] == nums[curr-1] or nums[curr] > 0: # skip duplicates
                continue

            l, r = curr + 1, length - 1

            while l < r:
                localSum = nums[l] + nums[r] + nums[curr]

                if localSum == 0:
                    ans.append([nums[curr], nums[l], nums[r]])
                    r -= 1
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                elif localSum > 0:
                    r -= 1
                else:
                    l += 1
        return ans