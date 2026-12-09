class Solution:
    def is_balanced(self, s):
        pairs={')':'(', '}':'{', ']':'['}
        stack=[]
        for ch in s:
            if ch in "({[":
                stack.append(ch)
            else:
                if not stack:
                    return False
                if stack[-1]!=pairs[ch]:
                    return False
                stack.pop()
        return len(stack)==0

if __name__=="__main__":
    sol=Solution()
    s="({[]})"
    ans=sol.is_balanced(s)
    print(ans)