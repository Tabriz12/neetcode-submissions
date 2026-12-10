class Solution:
    def calPoints(self, operations: List[str]) -> int:


        st = []


        for op in operations:

            if op.isnumeric() or op.startswith("-"):

                st.append(int(op))
            
            elif op == "+":

                st.append(st[-1]+st[-2])
            
            elif op == "C":

                st.pop(-1)
            
            else:

                st.append(st[-1]*2)
        
        return sum(st)
        