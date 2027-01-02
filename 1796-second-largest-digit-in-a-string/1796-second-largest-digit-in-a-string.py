class Solution(object):
    def secondHighest(self, s):
        a = -1
        b = -1
        for i in s:
            if i.isdigit():
                if int(i) > a:
                    b = a
                    a = int(i)
                elif int(i) > b and int(i) < a:
                    b = int(i)
        return int(b)