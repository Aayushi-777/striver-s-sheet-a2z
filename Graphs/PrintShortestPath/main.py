import heapq
class Solution:
    def shortest_path(self, n, m, edges):
        adj=[[] for i in range(n+1)]
        for u, v, wt in edges:
            adj[u].append((v, wt))
            adj[v].append((u, wt))
        dist=[float("inf")]*(n+1)
        parent=[i for i in range(n+1)]
        dist[1]=0
        pq=[(0, 1)]
        while pq:
            d, node=heapq.heappop(pq)
            if d>dist[node]:
                continue
            for neighbour, wt in adj[node]:
                new_dist=d+wt
                if new_dist<dist[neighbour]:
                    dist[neighbour]=new_dist
                    parent[neighbour]=node
                    heapq.heappush(pq, (new_dist, neighbour))
        if dist[n]==float("inf"):
            return [-1]
        path=[]
        node=n
        while parent[node]!=node:
            path.append(node)
            node=parent[node]
        path.append(1)
        path.reverse()
        return [dist[n]]+path

if __name__=="__main__":
    sol=Solution()
    n=5
    m=6
    edges=[
    [1, 2, 2],
    [2, 5, 5],
    [2, 3, 4],
    [1, 4, 1],
    [4, 3, 3],
    [3, 5, 1]
    ]
    ans=sol.shortest_path(n, m, edges)
    print(ans)