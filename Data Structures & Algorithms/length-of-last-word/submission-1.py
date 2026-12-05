class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        y=s.strip()
        length=0
        i=len(y)-1
        while i>= 0 and y[i] != " ":
            length+=1
            i-=1
        return length
        