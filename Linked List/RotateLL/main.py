class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
class Solution:
    def rotate_ll(self, head, k):
        if head is None or head.next is None or k==0:
            return head
        length=1
        temp=head
        while temp.next is not None:
            length+=1
            temp=temp.next
        k=k%length
        if k==0:
            return head
        temp.next=head
        steps=length-k
        new_tail=head
        for i in range(steps-1):
            new_tail=new_tail.next
        new_head=new_tail.next
        new_tail.next=None
        return new_head

if __name__=="__main__":
    sol=Solution()
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)
    k=2
    new_head=sol.rotate_ll(head, k)
    temp=new_head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()