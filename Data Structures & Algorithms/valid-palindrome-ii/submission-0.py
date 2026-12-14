class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        l=0
        r=len(s)-1
        while l<=r:
            if s[l]==s[r]:
                l+=1
                r-=1
            elif s[l]!=s[r]:
                leftskip=s[l+1:r+1]
                rightskip=s[l:r]
                if leftskip==leftskip[::-1] or rightskip==rightskip[::-1]:
                    return True
                else:
                    return False
            
                
            
        return True
        

        