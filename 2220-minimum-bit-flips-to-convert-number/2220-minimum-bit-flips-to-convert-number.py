class Solution(object):
    def minBitFlips(self, start, goal):
        n = start ^ goal
        a = 0
        while n > 0:
            n = n&(n-1)
            a+=1
        return a