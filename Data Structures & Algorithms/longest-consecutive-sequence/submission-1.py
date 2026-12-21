class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        
        nums = set(nums)

        mas = 0

        while nums:

            el = nums.pop()

            l,r = el-1, el+1

            while l in nums:

                nums.remove(l)

                l -= 1
                
            while r in nums:

                nums.remove(r)

                r+=1
            
            mas = max(r-l-1, mas)
        
        return mas







        



        