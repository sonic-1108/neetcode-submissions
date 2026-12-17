class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        left = 0
        cnt = Counter(s1)
        for i in range(len(s2) - n + 1):
            result = s2[i:i+n]
            if Counter(result) == cnt:
                return True
        return False
