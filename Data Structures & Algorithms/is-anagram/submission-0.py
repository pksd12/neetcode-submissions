class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        l1=len(s)
        l2=len(t)
        list1=[]
        list2=[]
        if l1==l2:
            for i in range (l1):
                list1.append(s[i])
                list2.append(t[i])
            
            list1.sort()
            list2.sort()
            for i in range (l1):
                if list1[i]!= list2[i]:
                    return False
            else :
                return True

        else:
            return False
        




        