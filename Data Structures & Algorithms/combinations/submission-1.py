class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:

        
        res = []

        
        def comb(i, path):


            if len(path) == k:

                res.append(path)
                return
            

            for j in range(i, n+1):


                comb(j+1, path + [j])

        
        comb(1, [])

        return res





        