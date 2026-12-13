class Solution:

    def back2track(self, nums):

        max_val = 0

        def backtrack(tot, choices):

            nonlocal max_val

            if len(choices) == 2:

                max_val = max(tot, max_val)
                return

            for i in range(1, len(choices)-1):

                curr = choices[i-1] * choices[i] * choices[i+1]
                tot+= curr

                new_choices = choices[:]

                new_choices.pop(i)

                backtrack(tot, new_choices)

                tot -= curr

        
        choices = [1] + nums + [1]

        backtrack(0, choices)

        return max_val

    def reverse_jutsu(self, nums):

        dp = {}

        def dfs(l,r):


            if l == r:
                return 0

            tpl = (l, r)
            if tpl in dp:
                return dp[tpl]

            best = 0
            for i in range(l, r):
                curr = nums[l-1] * nums[i] * nums[r] + dfs(l, i) + dfs(i+1, r)
                if curr > best:
                    best = curr

            dp[tpl] = best
            return best
        

        nums = [1] + nums + [1]

        return dfs(1, len(nums)-1)





    def maxCoins(self, nums: List[int]) -> int:
        
        """

        [5,3, 7, 6]

        3*7*6 + 5*3*6

        5*3*7 + 5*7*6

        [2,12, 11, 1]

        12 * 11 * 1 + 2 * 12 * 1

        2*12*11 + 2 * 11 * 1

        [1, 1, 12, 12, 12]

        1 * 1 * 12 + 
        """

        return self.reverse_jutsu(nums)

        

                









