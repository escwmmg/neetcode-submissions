class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sf = []
        tf = []
        for i in range(len(s)):
            sf.append(s[i])
        for j in range(len(t)):
            tf.append(t[j])
        sf.sort()
        tf.sort()
        if sf == tf:
            return True
        else:
            return False

