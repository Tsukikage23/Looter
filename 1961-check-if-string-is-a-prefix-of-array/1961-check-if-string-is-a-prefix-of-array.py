class Solution(object):
    def isPrefixString(self, s, words):
        a = ""
        for i in words:
            a+=i
            if a == s:
                return True
        return False