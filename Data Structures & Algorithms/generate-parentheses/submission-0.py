class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []                      
        item = ""                        
        self.generateitem(item, 0, 0, n, result)
        return result

    def generateitem(self, item, count_opening, count_closing, n, result):
        if count_opening == n and count_closing == n:      
            result.append(item)
            return

        if count_opening < n:                              
            output = self.opening(item)
            self.generateitem(output, count_opening + 1, count_closing, n, result)

        if count_closing < count_opening:                 
            output = self.closing(item)
            self.generateitem(output, count_opening, count_closing + 1, n, result)

    def opening(self, item):
        return item + "("                

    def closing(self, item):
        return item + ")"








        