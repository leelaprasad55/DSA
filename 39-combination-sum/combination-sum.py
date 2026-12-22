class Solution:
    def combinationSum(self, nums, t):
        l=[]
        def trav(i,t,a):
            if t==0:
                l.append(a[:])
                return 
            if i==len(nums):
                return 
            if nums[i]<=t:
                a.append(nums[i])
                trav(i,t-nums[i],a)
                a.pop()
            trav(i+1,t,a)

        trav(0,t,[])
        return l