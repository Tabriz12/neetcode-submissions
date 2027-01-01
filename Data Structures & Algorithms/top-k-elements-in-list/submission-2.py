class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        from collections import Counter

        freqs = Counter(nums)

        return [item for item,_ in freqs.most_common(k)]



