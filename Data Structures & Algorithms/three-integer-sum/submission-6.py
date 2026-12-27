class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # two pointer
        nums.sort()
        ans = set()
        length = len(nums)

        for a in range(length):
            if a != 0 and nums[a] == nums[a-1]:
                continue

            b, c = a + 1, length - 1

            while b < c:
                summ = nums[b] + nums[c]
                if summ == -(nums[a]):
                    ans.add((nums[a], nums[b], nums[c]))
                    b += 1
                    c -= 1
                elif summ < -(nums[a]):
                    b += 1
                else:
                    c -= 1
        return [list(item) for item in ans]
            




        # ------
        # non two - pointer
        
        # nums.sort()
        # length = len(nums)

        # ans = set()

        # for i in range(length):
        #     if i != 0 and nums[i - 1] == nums[i]:
        #         continue

        #     lookup = set()

        #     for j in range(i+1, length):
        #         if -(nums[i] + nums[j]) in lookup:
        #             ans.add((nums[i], nums[j], -(nums[i] + nums[j])))
        #         else:
        #             lookup.add(nums[j])
        # return [list(item) for item in ans]
