class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        l=1
        r=max(piles)
        
        while l<r:
            mid=(l+r)//2
            count=0
            for j in range(len(piles)):
                count+=math.ceil(piles[j]/mid)
            if count<=h:
                r=mid
            else:
                l=mid+1
        return l
        