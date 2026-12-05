class Solution(object):
    def resultingString(self, s):
        stack = []
        for i in s:
            if stack:
                p = ord(stack[-1]) - ord('a')
                c = ord(i) - ord('a')
                if (p + 1) % 26 == c or (p - 1) % 26 == c:
                    stack.pop()
                    continue
            stack.append(i)
        return "".join(stack)