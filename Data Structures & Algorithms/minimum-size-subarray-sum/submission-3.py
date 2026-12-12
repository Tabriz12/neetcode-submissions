class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        INF = float("inf")
        res = INF


        l=r=0

        cur = 0

        while r < len(nums):

            cur+=nums[r]
            r+=1


            while cur >= target:

                res = min(r-l, res)

                cur-= nums[l]

                l+=1

                

        
        return res if res != INF else 0
        


            
        

        