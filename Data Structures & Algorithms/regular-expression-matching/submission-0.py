class Solution:


    
    def lazyloading(self, s, p):

        import re
        return re.fullmatch(p,s) is not None


    def isMatch(self, s: str, p: str) -> bool:

        #return self.lazyloading(s,p)


        i,j = len(s)-1, len(p)-1

        from functools import cache
        @cache
        def dfs(i,j):

            if j < 0:
                return i < 0
            

            match = s[i] == p[j] or p[j] == '.'


            if p[j] == '*':

                match = i >=0 and (s[i] == p[j-1] or p[j-1] == '.')

                return (match and dfs(i-1, j)) or dfs(i, j - 2) 
            
            match = i>= 0 and (s[i] == p[j] or p[j] == '.')

            return match and dfs(i-1,j-1)
        
        return dfs(i,j)


            




            

            


            
            