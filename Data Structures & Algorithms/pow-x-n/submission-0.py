class Solution:
    def myPow(self, x: float, n: int) -> float:


        if n == 0:

            return 1.0

        pos =  n > 0

        n = abs(n)

        cnt = 0
        res = 1
        while cnt < n:
            
            cur = x # 2
            st = 1

            while st * 2 <= n-cnt:

                
                cur *= cur

                st*=2

            res*=cur
            cnt += st

        
        return res if pos else 1/res 
            



            




        


        