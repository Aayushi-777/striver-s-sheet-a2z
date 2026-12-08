class Solution:
    def no_of_enclaves(self, grid):
        n=len(grid)
        m=len(grid[0])
        visited=[[False]*m for i in range(n)]
        directions=[(-1, 0), (1, 0), (0, -1), (0, 1)]
        count=0
        def dfs(row, col):
            visited[row][col]=True
            for dr, dc in directions:
                nr=row+dr
                nc=col+dc
                if(0<=nr<n and 0<=nc<m and grid[nr][nc]==1 and not visited[nr][nc]):
                    dfs(nr, nc)
        for i in range(n):
            if grid[i][0]==1 and not visited[i][0]:
                dfs(i, 0)
            if grid[i][m-1]==1 and not visited[i][m-1]:
                dfs(i, m-1)
        for j in range(n):
            if grid[0][j]==1 and not visited[0][j]:
                dfs(0, j)
            if grid[n-1][j]==1 and not visited[n-1][j]:
                dfs(n-1, j)
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1 and not visited[i][j]:
                    count+=1
        return count

if __name__=="__main__":
    sol=Solution()
    grid = [
        [0, 0, 0, 0],
        [1, 0, 1, 0],
        [0, 1, 1, 0],
        [0, 0, 0, 0]
    ]
    print(sol.no_of_enclaves(grid))