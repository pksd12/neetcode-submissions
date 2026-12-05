class Solution:
    def scoreOfString(self, s: str) -> int:
        score=0
        l=len(s)
        for i in range(l-1):
            score+=abs(ord(s[i])- ord(s[i+1]))
        return score


             
        