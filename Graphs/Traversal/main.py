from collections import deque

class Solution:
    def dfs(self, adj):
        V=len(adj)
        visited=[False]*V
        res=[]
        def helper(node):
            visited[node]=True
            res.append(node)
            for neighbour in adj[node]:
                if not visited[neighbour]:
                    helper(neighbour)
        helper(0)
        return res

    def bfs(self, adj):
        V=len(adj)
        visited=[False]*V
        res=[]
        q=deque()
        q.append(0)
        visited[0]=True
        while q:
            node=q.popleft()
            res.append(node)
            for neighbour in adj[node]:
                if not visited[neighbour]:
                    visited[neighbour]=True
                    q.append(neighbour)
        return res

if __name__=="__main__":
    V=5
    edges=[[0, 1], [0, 2], [0, 3], [2, 4]]
    adj=[[] for _ in range(V)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    sol=Solution()
    print("DFS: ", sol.dfs(adj))
    print("BFS: ", sol.bfs(adj))