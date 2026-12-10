class Solution:
    def unique_bt(self, a, b):
        if a==b:
            return False
        elif a==2 or b==2:
            return True
        return False
if __name__=="__main__":
    sol=Solution()
    a=1
    b=2
    res=sol.unique_bt(a, b)
    print(res)