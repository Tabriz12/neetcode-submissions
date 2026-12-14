



class Solution:



    def comparator(self, w1, w2):

        for i in range(len(w1)):

            if w1[i] != w2[i]:

                return w1[i], w2[i]
        
        return "", ""


    def foreignDictionary(self, words: List[str]) -> str:

        from collections import deque, defaultdict as dd
        adj = dd(list)
        cons = dd(int)

        letters = set()
        for w in words:
            for c in w:
                letters.add(c)



        
        for i in range(len(words)-1):

            w1,w2 = words[i], words[i+1]

            try:
                a,b = self.comparator(w1, w2)
            
            except:
                return ""
            
            if not a: continue
            
            adj[a].append(b)

            cons[b] +=1
        

        q = deque()
        for k in adj.keys():

            if cons[k] == 0:

                q.append(k)
        
        proc = 0
        res = ""
        while q:

            top =  q.popleft()

            res += top

            for nei in adj[top]:

                cons[nei] -= 1

                if cons[nei] == 0:

                    q.append(nei)
        

        if len(adj.keys()) != len(res): return ""

        for c in letters.difference(set(res)):

            res+=c
        
        return res
 
        


                








        




            














        