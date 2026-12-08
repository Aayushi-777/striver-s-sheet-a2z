class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Solution:
    def delete_nth_node_from_end(self, head, n):
        dummy=Node(0)
        dummy.next=head
        slow=dummy
        fast=dummy
        for i in range(n):
            fast=fast.next
        while fast.next is not None:
            fast=fast.next
            slow=slow.next
        slow.next=slow.next.next
        return dummy.next

if __name__=="__main__":
    sol=Solution()
    head=Node(1)
    head.next=Node(2)
    head.next.next=Node(3)
    head.next.next.next=Node(4)
    head.next.next.next.next=Node(5)
    new_head=sol.delete_nth_node_from_end(head, 2)
    temp=head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()