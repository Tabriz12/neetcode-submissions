class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        sorted_dic = defaultdict(list)

        for s in strs:

            tup = [0] *26

            for c in s:

                tup[ord(c)-ord("a")]+=1
            
            sorted_dic[tuple(tup)].append(s)
        res = []
        for v in sorted_dic.values():
            res.append(v)
        
        del sorted_dic
        del tup
        
        return res







        