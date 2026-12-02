class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        self.res = 0
        
        def dfs(i, cur):
            if i == len(nums):
                return
            cur.append(nums[i])
            dfs(i+1,cur)
            r = 0
            for n in cur:
                r ^= n
            
            self.res += r
            cur.pop()
            dfs(i+1,cur)

        dfs(0,[])

        
        return self.res