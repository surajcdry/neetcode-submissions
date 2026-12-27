class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        length = len(nums)

        ans = set()

        for i in range(length):
            if i != 0 and nums[i - 1] == nums[i]:
                continue

            lookup = set()

            for j in range(i+1, length):
                if -(nums[i] + nums[j]) in lookup:
                    ans.add((nums[i], nums[j], -(nums[i] + nums[j])))
                else:
                    lookup.add(nums[j])
        return [list(item) for item in ans]
