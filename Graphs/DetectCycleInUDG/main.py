class Solution:
    def is_cycle_udg(self, adj, V):
        visited=[False]*V
        def dfs(node, parent):
            visited[node]=True
            for neighbour in adj[node]:
                if not visited[neighbour]:
                    if dfs(neighbour, node):
                        return True
                elif neighbour!=parent:
                    return True
            return False
        for i in range(V):
            if not visited[i]:
                if dfs(i, -1):
                    return True
        return False

if __name__=="__main__":
    sol=Solution()
    V=6
    adj = [
        [1, 3],
        [0, 2, 4],
        [1, 5],
        [0, 4],
        [1, 3, 5],
        [2, 4]
    ]
    ans=sol.is_cycle_udg(adj, V)
    print(ans)