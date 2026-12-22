
class Solution:
    def combinationSum2(self, candidates, target):
        res = []
        candidates.sort()

        def dfs(i, path, cur):
            if cur == target:
                res.append(path[:])
                return

            for j in range(i, len(candidates)):
                # Skip duplicates at the same recursion level
                if j > i and candidates[j] == candidates[j - 1]:
                    continue

                # Sorted array lets us prune
                if cur + candidates[j] > target:
                    break

                path.append(candidates[j])
                dfs(j + 1, path, cur + candidates[j])
                path.pop()

        dfs(0, [], 0)
        return res
