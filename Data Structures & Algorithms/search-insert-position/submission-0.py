class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:


        l,r = 0, len(nums)

        while l<r:
            m = (l+r) // 2
            

            match nums[m]:

                case x if x == target:
                    return m
                
                case x if x > target:

                    r = m
                case _:

                    l = m+1

        return l

        