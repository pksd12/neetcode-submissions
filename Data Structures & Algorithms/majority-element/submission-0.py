class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count={}#hash map
        res,maxcount=0,0#track of max value
        for n in nums:
            count[n]=1+count.get(n,0)# current count , add if already not there
            if count[n]> maxcount:
                res=n
                maxcount= count[n]
            else:
                res=res
                maxcount= maxcount
        return res

        