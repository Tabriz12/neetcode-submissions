# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    def serialize(self, root: Optional[TreeNode]) -> str:

        if not root:
            return ""

        
        res = ""
        
        q = [root]


        while q:
            

            node = q.pop(0)
            
            if node: 
                

                res += str(node.val) + "."

                q.append(node.left)
                q.append(node.right)                            
            
            else:

                res += "x."
                                
        return res[:-1]



        

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        if not data: return None


        vals =  data.split(".")


        root = TreeNode(int(vals[0]))

        q = [root]

        i = 1

        while q:

            top = q.pop(0)


            if vals[i] != "x":

                l = TreeNode(int(vals[i]))

                top.left = l

                q.append(l)

            
            i+=1

            if vals[i] != "x":

                r = TreeNode(int(vals[i]))

                top.right = r

                q.append(r)


            i+=1
        

        return root
        





            














