class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(o, c, path):
            if o == c and o == n:
                res.append("".join(path))
                return
            
            if o < n:
                path.append('(')
                dfs(o + 1, c, path)
                path.pop()
            
            if o > c:
                path.append(')')
                dfs(o, c + 1, path)
                path.pop()

        dfs(0, 0, [])
        return res