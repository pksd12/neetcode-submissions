class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        l1=len(nums)
        ans=[]
        for i in range (2):
            for n in range(l1):
                ans.append(nums[n])

        return ans

        