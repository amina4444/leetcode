class Solution(object):
    def reverseString(self, s):
        i  = 0
        n = len(s) - 1
        while i < n:
            s[i],s[n] = s[n],s[i]

            i += 1
            n -= 1
            
        """
        :type s: List[str]
        :rtype: None Do not return anything, modify s in-place instead.
        """
        