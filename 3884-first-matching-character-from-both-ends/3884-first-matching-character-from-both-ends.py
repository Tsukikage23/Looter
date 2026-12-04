class Solution(object):
    def firstMatchingIndex(self, s):
        i = 0
        n = len(s)
        j = n-1
        while i <= j:
            if s[i] == s[j]:
                return i
            i+=1
            j-=1
        return -1