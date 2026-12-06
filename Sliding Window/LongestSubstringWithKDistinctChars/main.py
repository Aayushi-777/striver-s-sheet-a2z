class Solution:
    def longest_k_distinct(self, s, k):
        left=0
        max_len=0
        freq={}
        for right in range(len(s)):
            ch=s[right]
            freq[ch]=freq.get(ch, 0)+1
            while len(freq)>k:
                left_ch=s[left]
                freq[left_ch]-=1
                if freq[left_ch]==0:
                    del freq[left_ch]
                left+=1
            max_len=max(max_len, right-left+1)
        return max_len

if __name__=="__main__":
    sol=Solution()
    s="eceba"
    k=2
    print(sol.longest_k_distinct(s, k))
