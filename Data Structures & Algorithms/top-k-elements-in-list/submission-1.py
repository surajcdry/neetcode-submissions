class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        lookup = collections.Counter(nums)
        lookup = sorted(lookup, key=lambda v: lookup[v], reverse=True) # using a lambda function to sort by value instead of the key

        return lookup[:k] # return upto the kth index (0 to k-1)