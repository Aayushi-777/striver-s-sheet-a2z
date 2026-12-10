import heapq
class Solution:
    def dijkstra(self, V, edges, S):
        adj=[[] for i in range(V)]
        for u, v, wt in edges:
            adj[u].append((v, wt))
            adj[v].append((u, wt))
        dist=[float("inf")]*V
        dist[S]=0
        pq=[(0, S)]
        while pq:
            d, node=heapq.heappop(pq)
            if d>dist[node]:
                continue
            for neighbour, wt in adj[node]:
                new_dist=d+wt
                if new_dist<dist[neighbour]:
                    dist[neighbour]=new_dist
                    heapq.heappush(pq, (new_dist, neighbour))
        return dist

if __name__=="__main__":
    sol=Solution()
    V=3
    edges=[[0, 1, 1], [0, 2, 6], [1, 2, 3]]
    S=2
    ans=sol.dijkstra(V, edges, S)
    print(ans)