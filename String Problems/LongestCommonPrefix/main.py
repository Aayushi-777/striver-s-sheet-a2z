class Solution:
    def longest_prefix(self, strs):
        if not strs:
            return ""
        prefix=strs[0]
        for i in range(1, len(strs)):
            while not strs[i].startswith(prefix):
                prefix=prefix[:-1]
                if prefix=="":
                    return ""
        return prefix

if __name__=="__main__":
    sol=Solution()
    strs=["interview", "internet", "internal", "interval"]
    ans=sol.longest_prefix(strs)
    print(f"The longest prefix is: {ans}")