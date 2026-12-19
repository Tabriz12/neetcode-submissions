import random
class Solution:

    def __init__(self, w: List[int]):

        cur = 0
        self.probs = []

        for val in w:

            cur +=val

            self.probs.append(cur)
        
        self.last = self.probs[-1]

    def pickIndex(self) -> int:

        rand = random.randint(1, self.last)

        l,r = 0, len(self.probs)

        while l < r:

            mid = (l+r) // 2

            if rand == self.probs[mid]:

                return mid
            
            elif rand > self.probs[mid]:

                l = mid + 1

            else:

                r = mid
        
        return l





        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()