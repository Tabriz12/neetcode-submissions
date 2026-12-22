class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict as dd

        res = dd(list)

        for w in strs:

            res[''.join(sorted(w))].append(w)
        

        return [v for _,v in res.items()]

        