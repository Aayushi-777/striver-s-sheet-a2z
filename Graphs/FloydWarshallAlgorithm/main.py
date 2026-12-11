class Solution:
    def shortest_distance(self, matrix):
        n=len(matrix)
        for i in range(n):
            for j in range(n):
                if matrix[i][j]==-1:
                    matrix[i][j]=float("inf")
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    matrix[i][j]=min(matrix[i][j], matrix[k][j]+matrix[i][k])
        for i in range(n):
            for j in range(n):
                if matrix[i][j]==float("inf"):
                    matrix[i][j]=-1
        return matrix

if __name__=="__main__":
    sol=Solution()
    matrix=[
        [0, 2, -1, -1],
        [1, 0, 3, -1],
        [-1, -1, 0, 1],
        [3, 5, 4, 0]
    ]
    ans=sol.shortest_distance(matrix)
    for row in ans:
        print(row)