class Solution:
    def no_of_islands(self, grid):
        n=len(grid)
        m=len(grid[0])
        visited=[[False]*m for i in range(n)]
        count=0
        directions=[(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, 1), (-1, 1), (1, -1)]
        def dfs(row, col):
            visited[row][col]=True
            for dr, dc in directions:
                nr=row+dr
                nc=col+dc
                if(0<=nr<n and 0<=nc<m and grid[nr][nc]=='1' and not visited[nr][nc]):
                    dfs(nr, nc)
        for i in range(n):
            for j in range(m):
                if grid[i][j]=='1' and not visited[i][j]:
                    count+=1
                    dfs(i, j)
        return count

if __name__=="__main__":
    sol=Solution()
    grid = [
        ['1', '1', '1', '0', '1'],
        ['1', '0', '0', '0', '0'],
        ['1', '1', '1', '0', '1'],
        ['0', '0', '0', '1', '1']
    ]
    print(sol.no_of_islands(grid))