class Solution:
    def merge_sort(self, arr):
        if len(arr)<=1:
            return arr
        mid=len(arr)//2
        left=self.merge_sort(arr[:mid])
        right=self.merge_sort(arr[mid:])
        return self.merge(left, right)
    def merge(self, left, right):
        i=0
        j=0
        res=[]
        while i<len(left) and j<len(right):
            if left[i]<right[j]:
                res.append(left[i])
                i+=1
            else:
                res.append(right[j])
                j+=1
        while i<len(left):
            res.append(left[i])
            i+=1
        while j<len(right):
            res.append(right[j])
            j+=1
        return res     

if __name__=="__main__":
    sol=Solution()
    arr=[5, 10, 65, 75, 45, 35, 67]
    arr=sol.merge_sort(arr)
    print("After merge sort:")
    print(*arr)

# Time Complexity: O(N*logN)
# Space Complexity: O(N)