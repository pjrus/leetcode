class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        sDict = {}
        tDict = {}

        for i in range(len(s)):
            sDict[s[i]] = 0
            tDict[t[i]] = 0

        for i in range(len(s)):
            sDict[s[i]] += 1
            tDict[t[i]] += 1

        for key in sDict.keys():
            if key not in tDict.keys():
                return False
            else:
                if sDict[key] != tDict[key]:
                    return False
        return True
