class Solution:
    def number_of_provinces(self, adj):
        V=len(adj)
        visited=[False]*V
        count=0
        def dfs(node):
            visited[node]=True
            for neighbour in range(V):
                if adj[node][neighbour]==1 and not visited[neighbour]:
                    dfs(neighbour)
        for i in range(V):
            if not visited[i]:
                count+=1
                dfs(i)
        return count

if __name__=="__main__":
    sol=Solution()
    adj = [
        [1, 0, 0, 1],
        [0, 1, 1, 0],
        [0, 1, 1, 0],
        [1, 0, 0, 1]
    ]
    print(sol.number_of_provinces(adj))
