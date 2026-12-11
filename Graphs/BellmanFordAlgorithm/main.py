class Solution:
    def bellman_ford(self, V, edges, S):
        dist=[float("inf")]*V
        dist[S]=0
        for i in range(V-1):
            for u, v, wt in edges:
                if dist[u]!=float("inf"):
                    if dist[u]+wt<dist[v]:
                        dist[v]=dist[u]+wt
        for u, v, wt in edges:
            if dist[u]!=float("inf"):
                if dist[u]+wt<dist[v]:
                    return [-1]
        return dist

if __name__=="__main__":
    sol=Solution()
    V=6
    edges=[
        [3, 2, 6],
        [5, 3, 1],
        [0, 1, 5],
        [1, 5, -3],
        [1, 2, -2],
        [3, 4, -2],
        [2, 4, 3]
    ]
    S=0
    ans=sol.bellman_ford(V, edges, S)
    print(ans)
