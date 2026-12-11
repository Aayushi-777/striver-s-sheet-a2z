class Solution:
    def find_city(self, n, edges, dist_thresh):
        dist=[[float("inf")]*n for i in range(n)]
        for i in range(n):
            dist[i][i]=0
        for u, v, wt in edges:
            dist[u][v]=wt
            dist[v][u]=wt
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    dist[i][j]=min(dist[i][j], dist[i][k]+dist[k][j])
        min_count=float("inf")
        ans=-1
        for i in range(n):
            count=0
            for j in range(n):
                if i!=j and dist[i][j]<=dist_thresh:
                    count+=1
            if count<=min_count:
                min_count=count
                ans=i
        return ans

if __name__=="__main__":
    sol=Solution()
    n=4
    edges=[
        [0, 1, 3],
        [1, 2, 1],
        [1, 3, 4],
        [2, 3, 1]
    ]
    dist_thresh=4
    ans=sol.find_city(n, edges, dist_thresh)
    print(ans)