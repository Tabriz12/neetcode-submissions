class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        from collections import defaultdict
        sorted_dic = defaultdict(list)


        for s in strs:

            tup = [0] *26

            for c in s:

                i = ord(c)-ord("a")
                tup[i]+=1
            
            sorted_dic[tuple(tup)].append(s)
        
        return list(sorted_dic.values())







        