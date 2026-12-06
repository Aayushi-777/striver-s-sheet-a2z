class Solution:
    def num_subarray_with_sum(self, arr, goal):
        def atMost(k):
            if k<0:
                return 0
            left=0
            count=0
            total=0
            for right in range(len(arr)):
                total+=arr[right]
                while total>k:
                    total-=arr[left]
                    left+=1
                count+=right-left+1
            return count
        return atMost(goal)-atMost(goal-1)

if __name__=="__main__":
    sol=Solution()
    arr=[1, 0, 1, 0, 1]
    goal=2
    print(sol.num_subarray_with_sum(arr, goal))