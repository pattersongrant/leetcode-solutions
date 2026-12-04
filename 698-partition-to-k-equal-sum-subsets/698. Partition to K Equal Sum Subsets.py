class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:        
        used = [False] * len(nums)
        target = sum(nums) / k

        if max(nums) > target or target != sum(nums) // k:
            return False
        def backtrack(i, k, subsetSum):
            if k == 0:
                return True
            if subsetSum == target:
                return backtrack(0, k-1, 0)
            for j in range(i, len(nums)):
                if used[j] or nums[j] + subsetSum > target:
                    continue
                used[j] = True
                if backtrack(j+1,k,subsetSum+nums[j]):
                    return True
                used[j] = False
                if subsetSum == 0 and j == 0:
                    return False
            return False

        return backtrack(0, k, 0)