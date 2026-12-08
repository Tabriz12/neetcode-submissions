class StockSpanner:

    def __init__(self):


        self.prices = [100001]
        self.spans = [0]        

    def next(self, price: int) -> int:

        cur = 1

        i = len(self.prices)-1

        while i >= 0:

            step = self.spans[i]

            if price > self.prices[i]:

                
                i -= step

                cur += step

            else:
                

                cur = step + cur if price == self.prices[i] else cur
                break
        
        self.prices.append(price)
        self.spans.append(cur)
        
        return cur











        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)