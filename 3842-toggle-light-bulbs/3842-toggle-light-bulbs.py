class Solution(object):
    def toggleLightBulbs(self, bulbs):
        a = [False]*101
        for i in bulbs:
            a[i] = not a[i]
        b = []
        for i in range(len(a)):
            if a[i]:
                b.append(i)
        return b