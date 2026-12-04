class Solution(object):
    def beautifulSubstrings(self, s, k):
        a = "aeiou"
        b = 0
        for i in range(len(s)):
            c = 0
            v = 0
            for j in range(i,len(s)):
                if s[j] in a:
                    v+=1
                else:
                    c+=1
                if v == c and (c*v)%k == 0:
                    b+=1
        return b