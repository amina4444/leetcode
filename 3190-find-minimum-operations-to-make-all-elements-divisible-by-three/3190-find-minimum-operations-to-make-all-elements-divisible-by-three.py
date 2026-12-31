class Solution(object):
    def minimumOperations(self, nums):
        return sum(x % 3 != 0 for x in nums)
        """
        :type nums: List[int]
        :rtype: int
        """
        