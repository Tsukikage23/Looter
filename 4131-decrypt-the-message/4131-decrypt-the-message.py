class Solution(object):
    def decryptMessage(self, s):
        b = s.split(" ")
        ans = []
        for i in range(len(b)):
            word,k = b[i].split("#")
            c = int(k)%26
            a = ""
            for j in range(len(word)):
                a += chr(ord("a") + (ord(word[j]) - ord('a') - c) % 26)
            ans.append(a)
        return " ".join(ans)