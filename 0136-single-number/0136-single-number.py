class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        r = 0
        for n in nums:
            r ^= n
        return r

        