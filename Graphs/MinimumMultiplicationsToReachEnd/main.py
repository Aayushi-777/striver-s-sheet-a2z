from collections import deque
class Solution:
    def minimum_multiplications(self, arr, start, end):
        mod=100000
        if start==end:
            return 0
        dist=[float("inf")]*mod
        dist[start]=0
        q=deque()
        q.append(start)
        while q:
            node=q.popleft()
            for num in arr:
                new_node=(node*num)%mod
                if dist[node]+1<dist[new_node]:
                    dist[new_node]=dist[node]+1
                    if new_node==end:
                        return dist[node]+1
                    q.append(new_node)
        return -1

if __name__=="__main__":
    sol=Solution()
    arr=[2, 5, 7]
    start=3
    end=30
    ans=sol.minimum_multiplications(arr, start, end)
    print(ans)