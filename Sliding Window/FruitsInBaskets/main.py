class Solution:
    def fruits_in_baskets(self, fruits):
        left=0
        freq={}
        max_len=0
        for right in range(len(fruits)):
            fruit=fruits[right]
            freq[fruit]=freq.get(fruit, 0)+1
            while len(freq)>2:
                left_fruit=fruits[left]
                freq[left_fruit]-=1
                if freq[left_fruit]==0:
                    del freq[left_fruit]
                left+=1
            max_len=max(max_len, right-left+1)
        return max_len

if __name__=="__main__":
    sol=Solution()
    fruits=[1, 2, 3, 2, 2]
    print(sol.fruits_in_baskets(fruits))
