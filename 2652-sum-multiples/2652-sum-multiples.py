class Solution(object):
    def sumOfMultiples(self, n):
        count = 0
        for q in range(1,n + 1):
            if q % 3 == 0 or q % 5 == 0 or q % 7 == 0:
                count += q
        return count

        """
        :type n: int
        :rtype: int
        """
        