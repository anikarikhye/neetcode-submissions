class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = [[nums[0]]]                         
        m = len(nums)
        for i in range(1, m):                        
            element = nums[i]
            result = self.create(result, element)     
        return result

    def create(self, result, element):
        n = len(result[0])
        positions = n + 1
        new_result = []
        for i in range(positions):
            for xelement in result:
                felement = xelement[:i] + [element] + xelement[i:]   
                new_result.append(felement)
        return new_result