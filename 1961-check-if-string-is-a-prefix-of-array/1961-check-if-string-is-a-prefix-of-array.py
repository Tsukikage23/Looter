class Solution(object):
    def isPrefixString(self, s, words):
        a = ""
        for i in words:
            a+=i
            if len(a) >= len(s):
                break
        return a == s