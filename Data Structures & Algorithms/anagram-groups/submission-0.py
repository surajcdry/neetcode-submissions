class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lookup = defaultdict(list) # so that we don't have to initialize a val when doesn't exist, must give a default type such as "list"
        
        for s in strs:
            key = "".join(sorted(s)) # using a sorted(something) instead of something.sort() because .sort() does it in place and returns None. we don't want to change the original value and we also don't want to get None, we want the actual result which we will use for the key
            lookup[key].append(s)

        return list(lookup.values()) # cannot just returns .values()