class Node:
    def __init__(self, data):
        self.data=data
        self.prev=None
        self.next=None
class Solution:
    def delete_tail(self, head):
        if head is None or head.next is None:
            return None
        temp=head
        while temp.next is not None:
            temp=temp.next
        temp.prev.next=None
        temp.prev=None
        return head

if __name__=="__main__":
    sol=Solution()
    head = Node(1)
    head.next=Node(2)
    head.next.next=Node(3)
    head.next.prev=head
    head.next.next.prev=head.next
    new_head=sol.delete_tail(head)
    temp=new_head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()
