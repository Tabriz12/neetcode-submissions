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

        for _ in range(k % len(nums)):

            for i in range(len(nums)-1, 0, -1):

                nums[i], nums[i-1] = nums[i-1], nums[i]

        

        

        

        
        