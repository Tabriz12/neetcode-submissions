class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        from collections import defaultdict
        sorted_dic = defaultdict(list)


        for s in strs:

            sorted_dic["".join(sorted(s))].append(s)

        
        res = []
        for v in sorted_dic.values():

            res.append(v)
        
        return res







        