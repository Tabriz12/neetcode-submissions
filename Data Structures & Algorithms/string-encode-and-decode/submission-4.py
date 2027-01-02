class Solution:

    def encode(self, strs: List[str]) -> str:

        res = ""

        for s in strs:

            res+=format(len(s), '02x') + s
                
        return res



    def decode(self, s: str) -> List[str]:


        i = 0

        res = []

        while i+1 < len(s):

            dig = int(s[i] + s[i+1], 16)

            end = i+2+dig

            word = s[i+2:end]

            res.append(word)

            i = end
        
        return res





        
