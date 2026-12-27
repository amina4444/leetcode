class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        count = [0] * 101
        
        for num in nums:
            count[num] += 1
            
        for i in range(1, 101):
            count[i] += count[i - 1]
            
        return [0 if num == 0 else count[num - 1] for num in nums]
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        