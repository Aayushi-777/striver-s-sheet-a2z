class Solution:
    def is_cycle_dg(self, adj, V):
        visited=[False]*V
        path_visited=[False]*V
        def dfs(node):
            visited[node]=True
            path_visited[node]=True
            for neighbour in adj[node]:
                if not visited[neighbour]:
                    if dfs(neighbour):
                        return True
                elif path_visited[neighbour]:
                    return True
            path_visited[node]=False
            return False
        for i in range(V):
            if not visited[i]:
                if dfs(i):
                    return True
        return False

if __name__=="__main__":
    sol=Solution()
    V=6
    adj = [
        [1],
        [2, 5],
        [3],
        [4],
        [1],
        []
    ]
    ans=sol.is_cycle_dg(adj, V)
    print(ans)