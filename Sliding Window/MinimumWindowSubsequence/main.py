class Solution:
    def min_window(self, s1, s2):
        n=len(s1)
        m=len(s2)
        min_len=float("inf")
        i=0
        start=0
        while i<n:
            j=0
            while i<n:
                if s1[i]==s2[j]:
                    j+=1
                    if j==m:
                        break
                i+=1
            if j<m:
                break
            end=i
            j=m-1
            while i>=0:
                if s1[i]==s2[j]:
                    j-=1
                    if j<0:
                        break
                i-=1
            if end-i+1<min_len:
                min_len=end-i+1
                start=i
            i+=1
        if min_len==float("inf"):
            return ""
        return s1[start:start+min_len]

if __name__=="__main__":
    sol=Solution()
    s1="abcdebdde"
    s2="bde"
    ans=sol.min_window(s1, s2)
    print(ans)