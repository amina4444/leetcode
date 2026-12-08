class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        jew = set(jewels)
        count = 0
        for s in stones:
            if s in jew:
                count += 1
        return count


        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        