class Solution(object):
    def findWordsContaining(self, words, x):
        return [i for i, word in enumerate(words) if x in word]
        """
        :type words: List[str]
        :type x: str
        :rtype: List[int]
        """
        