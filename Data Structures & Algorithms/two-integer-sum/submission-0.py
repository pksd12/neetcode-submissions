class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l=len(nums)
        list=[]
        for i in range (l-1):
            x=target-nums[i]
            for j in range (i+1,l):
                if j==i:
                    continue
                else:
                    if nums[j]==x:
                        list.append(i)
                        list.append(j)
                        break

            

                        
                       
                        
        return list


