import heapq
class Solution:
    def minimum_effort_path(self, heights):
        n=len(heights)
        m=len(heights[0])
        dist=[[float("inf")]*m for i in range(n)]
        dist[0][0]=0
        pq=[(0, 0, 0)]
        directions=[(-1, 0), (1, 0), (0, 1), (0, -1)]
        while pq:
            effort, r, c=heapq.heappop(pq)
            if r==n-1 and c==m-1:
                return effort
            if effort>dist[r][c]:
                continue
            for dr, dc in directions:
                nr=r+dr
                nc=c+dc
                if 0<=nr<n and 0<=nc<m:
                    edge=abs(heights[r][c]-heights[nr][nc])
                    new_effort=max(effort, edge)
                    if new_effort<dist[nr][nc]:
                        dist[nr][nc]=new_effort
                        heapq.heappush(pq, (new_effort, nr, nc))
        return 0

if __name__=="__main__":
    sol=Solution()
    heights=[
    [1, 2, 2],
    [3, 8, 2],
    [5, 3, 5]
    ]
    ans=sol.minimum_effort_path(heights)
    print(ans)