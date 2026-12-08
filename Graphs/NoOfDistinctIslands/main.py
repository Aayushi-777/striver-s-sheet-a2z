class Solution:
    def no_of_distince_islands(self, grid):
        n=len(grid)
        m=len(grid[0])
        shapes=set()
        visited=[[False]*m for i in range(n)]
        directions=[(-1, 0), (1, 0), (0, -1), (0, 1)]
        def dfs(row, col, baseRow, baseCol, shape):
            visited[row][col]=True
            shape.append((row-baseRow, col-baseCol))
            for dr, dc in directions:
                nr=row+dr
                nc=col+dc
                if(0<=nr<n and 0<=nc<m and grid[nr][nc]==1 and not visited[nr][nc]):
                    dfs(nr, nc, baseRow, baseCol, shape)
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1 and not visited[i][j]:
                    shape=[]
                    dfs(i, j, i, j, shape)
                    shapes.add(tuple(shape))
        return len(shapes)

if __name__=="__main__":
    sol=Solution()

    grid = [
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 0, 1, 1],
        [0, 0, 0, 1, 1]
    ]
    print(sol.no_of_distince_islands(grid))