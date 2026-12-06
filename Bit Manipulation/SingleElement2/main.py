class Solution:
    def single_element(self, arr):
        ones=0
        twos=0
        for num in arr:
            ones=(ones^num) & ~twos
            twos=(twos^num) & ~ones
        return ones

if __name__=="__main__":
    sol=Solution()
    arr=[2, 2, 2, 3]
    print(sol.single_element(arr))