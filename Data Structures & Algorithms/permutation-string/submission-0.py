class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        d=Counter(s1)
        d2={}
        l=0
        size=len(s1)
        
        for i in range(len(s2)):
            if s2[i] in d2:
                d2[s2[i]]+=1
            else:
                d2[s2[i]]=1
            if i-l+1>size:
                d2[s2[l]]-=1
                if d2[s2[l]]==0:
                    del d2[s2[l]]
                l+=1
            if d==d2:
                return True
        return False
                
        