class Solution:
    def count_nice_subarrays(self, arr, goal):
        def atMost(k):
            left=0
            odd_count=0
            count=0
            for right in range(len(arr)):
                if arr[right]%2!=0:
                    odd_count+=1
                while odd_count>k:
                    if arr[left]%2!=0:
                        odd_count-=1
                    left+=1
                count+=right-left+1
            return count
        return atMost(goal)-atMost(goal-1)

if __name__=="__main__":
    sol=Solution()
    arr=[1, 1, 2, 1, 1]
    goal=3
    print(sol.count_nice_subarrays(arr, goal))
