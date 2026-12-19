class Solution(object):
    def theMaximumAchievableX(self, num, t):
        x = 0
        return (t * 2) + (num + 1) + (x - 1)
        """
        :type num: int
        :type t: int
        :rtype: int
        """
        