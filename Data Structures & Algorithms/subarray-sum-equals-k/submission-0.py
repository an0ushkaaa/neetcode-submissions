class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d={0:1}
        s=0
        count=0
        for r in range(len(nums)):
            s+=nums[r]
            t=s-k
            if t in d:
                count+=d[t]
            if s in d:
                d[s]+=1
            else:
                d[s]=1

                
        return count