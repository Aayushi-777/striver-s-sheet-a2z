class Solution:
    def find_number_of_components(self, edges, V):
        adj=[[] for _ in range(V)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visited=[False]*V
        count=0
        def dfs(node):
            visited[node]=True
            for neighbour in adj[node]:
                if not visited[neighbour]:
                    dfs(neighbour)
        for i in range(V):
            if not visited[i]:
                count+=1
                dfs(i)
        return count

if __name__=="__main__":
    sol=Solution()
    V=7
    edges=[[0, 1], [1, 2], [2, 3], [4, 5]]
    print(sol.find_number_of_components(edges, V))