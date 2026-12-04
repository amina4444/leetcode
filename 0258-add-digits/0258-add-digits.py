class Solution(object):
    def addDigits(self, num):
        while num > 9:
            s = 0
            while num > 0:
                d = num % 10
                s += d
                num //= 10
            num = s
        
        return  num
            
            
            
        """
        :type num: int
        :rtype: int
        """
        