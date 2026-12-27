class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # two pointer
        nums.sort()
        ans = []
        length = len(nums)

        for a in range(length):
            if nums[a] > 0:
                break
            if a != 0 and nums[a] == nums[a-1]:
                continue

            b, c = a + 1, length - 1

            while b < c:
                summ = nums[b] + nums[c]
                if summ == -(nums[a]):
                    ans.append([nums[a], nums[b], nums[c]])
                    while b < c and nums[b] == nums[b+1]:
                        b += 1
                    b += 1
                    c -= 1
                elif summ < -(nums[a]):
                    b += 1
                else:
                    c -= 1
        return ans
            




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
