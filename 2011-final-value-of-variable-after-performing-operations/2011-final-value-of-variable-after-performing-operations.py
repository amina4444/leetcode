class Solution(object):
    def finalValueAfterOperations(self, operations):
        x = 0
        for o in operations:
            if o == "++X" or o == "X++":
                x += 1
            elif o == "--X" or o == "X--":
                x -= 1
            else:
                o
        return x


        """
        :type operations: List[str]
        :rtype: int
        """
        