class Solution:
    def minimumBuckets(self, h: str) -> int:
        l=[0 if h[i]=='.' else 2 for i in range(len(h))]
        i=0
        c=0
        n=len(h)
        while i<n:
            if h[i]=='H':
                if i>0 and l[i-1]==1:
                    i+=1
                    continue
                if (i+1<n and l[i+1]==0):
                    l[i+1]=1
                    c+=1
                elif (i>0 and l[i-1]==0):
                    c+=1
                    l[i-1]=1
                else:
                    return -1
            i+=1
        return c
        
        