class Solution:
    def cheapest_flight(self, n, flights, src, dst, k):
        dist=[float("inf")]*n
        dist[src]=0
        for i in range(k+1):
            temp=dist.copy()
            for u, v, price in flights:
                if dist[u]!=float("inf"):
                    new_cost=dist[u]+price
                    if new_cost<temp[v]:
                        temp[v]=new_cost
            dist=temp
        if dist[dst]==float("inf"):
            return -1
        return dist[dst]

if __name__=="__main__":
    sol=Solution()
    n=4
    flights=[
    [0, 1, 100],
    [1, 2, 100],
    [2, 0, 100],
    [1, 3, 600],
    [2, 3, 200]
    ]
    src=0
    dst=3
    k=1
    ans=sol.cheapest_flight(n, flights, src, dst, k)
    print(ans)

