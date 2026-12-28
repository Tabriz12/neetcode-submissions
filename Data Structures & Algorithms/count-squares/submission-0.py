from collections import defaultdict
class CountSquares:

    def __init__(self):


        self.tuples = defaultdict(int)
        

    def add(self, point: List[int]) -> None:

        x,y = point

        self.tuples[(x,y)] += 1
        

    def count(self, point: List[int]) -> int:

        x1,y1 = point

        res = 0

        for k,v in self.tuples.items():

            x2,y2 = k

            if x1==x2 and y1==y2:
                continue

            dx,dy = x2-x1, y2-y1

            if abs(dx) == abs(dy) and (x1+dx,y1) in self.tuples and (x1, y1+dy) in self.tuples:

                res += v * self.tuples[(x1+dx,y1)] * self.tuples[(x1, y1+dy)]
        
        return res
        
