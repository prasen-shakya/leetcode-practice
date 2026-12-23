
class Solution:
    def combinationSum2(self, candidates, target):
        res = []
        candidates.sort()

        def dfs(i, path, cur):
            if cur == target:
                res.append(path[:])
                return
            
            if i >= len(candidates) or cur > target:
                return
            
            path.append(candidates[i])
            dfs(i + 1, path, cur + candidates[i])
            path.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            
            dfs(i + 1, path, cur)

        dfs(0, [], 0)
        return res
