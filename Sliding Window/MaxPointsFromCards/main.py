class Solution:
    def max_points(self, card_points, k):
        n=len(card_points)
        if k<0 or k>n:
            return -1
        if k==0:
            return 0
        if k==n:
            return sum(card_points)
        curr_score=0
        for i in range(k):
            curr_score+=card_points[i]
        max_score=curr_score
        right_idx=n-1
        for left_idx in range(k-1, -1, -1):
            curr_score-=card_points[left_idx]
            curr_score+=card_points[right_idx]
            right_idx-=1
            if curr_score>max_score:
                max_score=curr_score
        return max_score

if __name__=="__main__":
    sol=Solution()
    card_points=[1, 2, 3, 4, 5, 6, 1]
    k=3
    print(sol.max_points(card_points, k))