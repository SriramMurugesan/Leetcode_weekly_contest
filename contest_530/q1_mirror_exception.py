class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s=set(nums)
        for i in nums:
            x = str(i)
            r = int(x[::-1])
            if r not in s:
                return i
        return -1

        