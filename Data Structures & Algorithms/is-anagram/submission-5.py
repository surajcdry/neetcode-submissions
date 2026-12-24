class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        lookup = [0] * 26
        for char in s:
            lookup[(ord(char) - ord('a'))] += 1
        for char in t:
            lookup[(ord(char) - ord('a'))] -= 1
        return lookup == ([0] * 26)