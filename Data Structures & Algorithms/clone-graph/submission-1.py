"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        visited = {}

        def dfs(orig):
            if orig in visited:
                return visited[orig]
            
            copy = Node(orig.val)

            visited[orig] = copy

            for n in orig.neighbors:
                copy.neighbors.append(dfs(n))

            return copy
        
        return dfs(node)
