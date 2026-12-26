
class Node:

    def __init__(self):


        self.chld = {}

        self.word = None



class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        st = Node()

        ROWS = len(board)
        COLS = len(board[0])

        for w in words:

            cur = st

            for c in w:

                if c not in cur.chld:

                    cur.chld[c] = Node()

                cur = cur.chld[c]
            
            cur.word = w
        

        res = []

        def dfs(parent, r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS:
                return

            char = board[r][c]
            if char not in parent.chld:
                return

            node = parent.chld[char]
            if node.word is not None:
                res.append(node.word)
                node.word = None          

            board[r][c] = "#"             
            dfs(node, r - 1, c)
            dfs(node, r + 1, c)
            dfs(node, r, c - 1)
            dfs(node, r, c + 1)
            board[r][c] = char

            if not node.chld: # no need to find this word again
                del parent.chld[char]
        

        for r in range(ROWS):
            for c in range(COLS):

                dfs(st,r,c)


        return res
        






        


                    







        


