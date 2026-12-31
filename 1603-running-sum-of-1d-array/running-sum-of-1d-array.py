class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        l=[]
        for i in range(len(nums)):
            total=0
            for j in range(0,i+1):
                total+=nums[j]
            l.append(total)
        return l        

