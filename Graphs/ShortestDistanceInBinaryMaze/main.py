from collections import deque
class Solution:
    def shortest_path(self, grid, source, destination):
        n=len(grid)
        m=len(grid[0])
        sr, sc=source
        dr, dc=destination
        if grid[sr][sc]==0 or grid[dr][dc]==0:
            return -1
        dist=[[float("inf")]*m for i in range(n)]
        dist[sr][sc]=0
        q=deque()
        q.append((0, sr, sc))
        directions=[(-1, 0), (1, 0), (0, 1), (0, -1)]
        while q:
            d, r, c=q.popleft()
            if r==dr and c==dc:
                return d
            for dx, dy in directions:
                nr=r+dx
                nc=c+dy
                if (0<=nr<n and 0<=nc<m and grid[nr][nc]==1):
                    new_dist=d+1
                    if new_dist<dist[nr][nc]:
                        dist[nr][nc]=new_dist
                        q.append((new_dist, nr, nc))
        return -1

if __name__=="__main__":
    sol=Solution()
    grid=[
    [1, 1, 1, 1],
    [1, 1, 0, 1],
    [1, 1, 1, 1],
    [1, 1, 0, 0],
    [1, 0, 0, 1]
    ]
    source=[0, 1]
    destination=[2, 2]
    ans=sol.shortest_path(grid, source, destination)
    print(ans)
