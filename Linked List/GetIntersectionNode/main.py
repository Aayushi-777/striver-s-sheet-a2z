class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
class Solution:
    def get_intersection(self,  headA, headB):
        temp1=headA
        temp2=headB
        while temp1 is not temp2:
            if temp1 is None:
                temp1=headB
            else:
                temp1=temp1.next
            if temp2 is None:
                temp2=headA
            else:
                temp2=temp2.next
        return temp1.data

if __name__=="__main__":
    sol=Solution()
    common = Node(4)
    common.next = Node(5)
    headA = Node(1)
    headA.next = Node(2)
    headA.next.next = Node(3)
    headA.next.next.next = common
    headB = Node(7)
    headB.next = Node(8)
    headB.next.next = common
    res=sol.get_intersection(headA, headB)
    print(res)