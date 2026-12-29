class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = 0

        l, r = 0, 0

        temp = set()
        while r < len(s):
            if s[r] not in temp:
                temp.add(s[r])
                r += 1
                ans = max(ans, r - l)
            else:
                temp.remove(s[l])
                l += 1
        
        return ans