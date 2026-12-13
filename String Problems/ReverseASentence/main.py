class Solution:
    def reverse_sentence(self, s):
        arr=list(s.split(" "))
        arr.reverse()
        return " ".join(arr)

if __name__=="__main__":
    sol=Solution()
    s="amazing coding skills"
    res=sol.reverse_sentence(s)
    print(f"After reversing the sentence: {res}")