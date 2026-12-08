class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        if len(nums)<2:
            return 0
        mn=0
        ke=float('inf')
        s=sum(nums)
        n=len(nums)
        f=0
        for i in range(len(nums)):
            f+=nums[i]
            s-=nums[i]
            la=f//(i+1)
            ra=s//(n-i-1) if i<n-1 else 0
            if ke>abs(la-ra):
                ke=abs(la-ra)
                mn=i
        return mn

        