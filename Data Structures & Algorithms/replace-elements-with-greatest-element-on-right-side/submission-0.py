class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        l=len(arr)
        for i in range (l):
            if i==l-1:
                arr[i]=-1
            else:
                biggest=arr[i+1]
                for m in range(i+1,l):
                    if arr[m]>= biggest:
                        biggest=arr[m]
                        
                arr[i]=biggest
        
        return arr
        
                
                    

     
