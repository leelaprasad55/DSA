class Solution:
    def combinationSum2(self,nums: list[int], t: int) -> list[list[int]]:
        nums.sort()
        l=[]
        def code(i,t,a):
            if t==0:
                l.append(a[:])
                return 
            
            for j in range(i,len(nums)):
                if j>i and nums[j]==nums[j-1]:
                    continue
                if nums[j]>t:
                    break
                a.append(nums[j])
                code(j+1,t-nums[j],a)
                a.pop()
            

        code(0,t,[])
        l=list(set(tuple(x) for x in l))
        return list(l)
        