class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
        self.prev=None
class Solution:
    def merge_lists(self, head1, head2):
        dummy=Node(-1)
        curr=dummy
        temp1=head1
        temp2=head2
        while temp1 is not None and temp2 is not None:
            if temp1.data<=temp2.data:
                curr.next=temp1
                temp1=temp1.next
            else:
                curr.next=temp2
                temp2=temp2.next
            curr=curr.next
        if temp1 is not None:
            curr.next=temp1
        if temp2 is not None:
            curr.next=temp2
        return dummy.next

if __name__=="__main__":
    sol=Solution()
    head1=Node(2)
    head1.next=Node(4)
    head1.next.next=Node(7)
    head1.next.next.next=Node(9)
    head2=Node(1)
    head2.next=Node(2)
    head2.next.next=Node(5)
    head2.next.next.next=Node(6)
    new_head=sol.merge_lists(head1, head2)
    temp=new_head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()
