import heapq
class Solution:
    def mst_weight(self, V, adj):
        visited=[False]*V
        pq=[(0, 0)]
        mst_sum=0
        while pq:
            wt, node=heapq.heappop(pq)
            if visited[node]:
                continue
            visited[node]=True
            mst_sum+=wt
            for neighbour, weight in adj[node]:
                if not visited[neighbour]:
                    heapq.heappush(pq, (weight, neighbour))
        return mst_sum

if __name__=="__main__":
    sol=Solution()
    V=4
    adj=[
    [[1, 1], [3, 4]],
    [[0, 1], [2, 2]],
    [[1, 2], [3, 3]],
    [[0, 4], [2, 3]]
    ]
    mst_weight=sol.mst_weight(V, adj)
    print(mst_weight)