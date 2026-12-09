class Solution:
    def longest_repeating_char_replacement(self, s, k):
        left=0
        freq={}
        max_freq=0
        max_len=0
        for right in range(len(s)):
            freq[s[right]]=freq.get(s[right], 0)+1
            max_freq=max(max_freq, freq[s[right]])
            while (right-left+1)-max_freq>k:
                freq[s[left]]-=1
                left+=1
            max_len=max(max_len, right-left+1)
        return max_len

if __name__=="__main__":
    sol=Solution()
    s="AABABBA"
    k=1
    print(sol.longest_repeating_char_replacement(s, k))