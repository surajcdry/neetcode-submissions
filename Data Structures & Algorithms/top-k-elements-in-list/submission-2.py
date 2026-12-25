class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        lookup = collections.Counter(nums)
        lookup = sorted(lookup, key = lambda n: lookup[n], reverse = True)    
        return list(lookup[:k])