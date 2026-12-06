class Solution:
    def subarrays_with_k_distinct_ints(self, arr, k):
        def atMost(k):
            left=0
            count=0
            freq={}
            for right in range(len(arr)):
                ch=arr[right]
                freq[ch]=freq.get(ch, 0)+1
                while len(freq)>k:
                    left_ch=arr[left]
                    freq[left_ch]-=1
                    if freq[left_ch]==0:
                        del freq[left_ch]
                    left+=1
                count+=right-left+1
            return count
        return atMost(k)-atMost(k-1)

if __name__=="__main__":
    sol=Solution()
    arr=[1, 2, 1, 2, 3]
    k=2
    print(sol.subarrays_with_k_distinct_ints(arr, k))