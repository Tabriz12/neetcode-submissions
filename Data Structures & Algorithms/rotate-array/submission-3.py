class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """


        '''

        1,2,3,4,5,6,7
        7 1,2,3,4,5,6
        5 6 7   1 2 3

        

        5,6,7,1,2,3,4


        '''

        k = k % len(nums)

        def rev(nums, i, j):

            while i <= j:

                nums[i], nums[j] = nums[j], nums[i]

                i+=1
                j-=1
        

        rev(nums, 0, len(nums)-1)

        rev(nums,0, k-1)

        rev(nums, k, len(nums)-1)

        

        

        

        
        