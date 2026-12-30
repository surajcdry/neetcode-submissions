class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ans = 0
        l = 0
        lookup = {}

        for i in range(len(s)):
            lookup[s[i]] = lookup.get(s[i], 0) + 1
            if (i - l + 1) - max(lookup.values()) <= k:
                ans = max(ans, (i - l + 1))
            else:
                lookup[s[l]] -= 1
                l += 1
        return ans
