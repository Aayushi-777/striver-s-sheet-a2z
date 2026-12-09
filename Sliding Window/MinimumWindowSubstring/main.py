class Solution:
    def min_window(self, s, t):
        if len(t)>len(s):
            return ""
        freq={}
        for ch in t:
            freq[ch]=freq.get(ch, 0)+1
        left=0
        min_len=float("inf")
        count=len(t)
        start=0
        for right in range(len(s)):
            ch=s[right]
            if ch in freq:
                if freq[ch]>0:
                    count-=1
                freq[ch]-=1
            while count==0:
                if right-left+1<min_len:
                    min_len=right-left+1
                    start=left
                ch=s[left]
                if ch in freq:
                    freq[ch]+=1
                    if freq[ch]>0:
                        count+=1
                left+=1
        if min_len==float("inf"):
            return ""
        return s[start:start+min_len]

if __name__=="__main__":
    sol=Solution()
    s="ADOBEC0DEBANC"
    t="ABC"
    ans=sol.min_window(s, t)
    print(ans)
