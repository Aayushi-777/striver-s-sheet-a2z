class Solution:
    def number_of_substrings(self, s):
        freq={'a':0, 'b':0, 'c':0}
        left=0
        count=0
        for right in range(len(s)):
            freq[s[right]]+=1
            while freq['a']>0 and freq['b']>0 and freq['c']>0:
                count+=len(s)-right
                freq[s[left]]-=1
                left+=1
        return count

if __name__=="__main__":
    sol=Solution()
    s="abcba"
    print(sol.number_of_substrings(s))