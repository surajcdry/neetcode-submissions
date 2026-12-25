class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        lookup = collections.Counter(nums)
        lookup = sorted(lookup, key = lambda n: lookup[n], reverse = True) # most frequent = decreasing sort. lambda = sort by taking values as the key, not the keys
        return list(lookup[:k])