import heapq
class Solution:
    def network_delay(self, n, times, k):
        adj=[[] for i in range(n+1)]
        for u, v, wt in times:
            adj[u].append((v, wt))
        dist=[float("inf")]*(n+1)
        dist[k]=0
        pq=[(0, k)]
        while pq:
            time, node=heapq.heappop(pq)
            if time>dist[node]:
                continue
            for neighbour, wt in adj[node]:
                new_time=time+wt
                if new_time<dist[neighbour]:
                    dist[neighbour]=new_time
                    heapq.heappush(pq, (new_time, neighbour))
        for i in range(1, n+1):
            if dist[i]==float("inf"):
                return -1
        return max(dist[1:])

if __name__=="__main__":
    sol=Solution()
    times=[
        [2, 1, 1],
        [2, 3, 1],
        [3, 4, 1]
    ]
    n=4
    k=2
    ans=sol.network_delay(n, times, k)
    print(ans)