class Solution:
    def set_rightmost_unset_bit(self, n):
        return n | (n+1)

if __name__=="__main__":
    sol=Solution()
    n=13
    print(sol.set_rightmost_unset_bit(n))