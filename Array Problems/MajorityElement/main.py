class Solution:
    def majority_element(self, arr):
        freq={}
        n=len(arr)
        for num in arr:
            if num in freq:
                freq[num]+=1
            else:
                freq[num]=1
        for num in freq:
            if freq[num]>(n//2):
                return num
        return num

if __name__=="__main__":
    sol=Solution()
    arr=[1, 1, 1, 2, 2, 1]
    ans=sol.majority_element(arr)
    print(ans)