class Solution:
    def stoneGame(self, piles: list[int]) -> bool:
        cache = {}
        def dfs(l, r, diff, aTurn):
            c = (l,r,diff)
            if c in cache:
                return cache[c]
            if l > r:
                return diff > 0
            if aTurn:
                cache[c] = dfs(l+1,r,diff+piles[l],False)
                
                if cache[c]:
                    return True
                cache[c] = dfs(l,r-1,diff+piles[r],False)
                if cache[c]:
                    return True
            else:
                cache[c] = dfs(l+1,r,diff-piles[l],True)
                if cache[c]:
                    return True
                cache[c] = dfs(l,r-1,diff-piles[r],True)
                if cache[c]:
                    return True

        return dfs(0, len(piles)-1, 0, True)