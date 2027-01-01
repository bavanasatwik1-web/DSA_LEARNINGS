class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        nums.sort()
        result=list(map(lambda x:x**2,nums))
        
        result.sort()
        return result