class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
        self.prev=None

class Solution:
    def delete_kth_node(self, head, k):
        if head is None:
            return None
        temp=head
        count=1
        while temp is not None and count<k:
            temp=temp.next
            count+=1
        if temp is None:
            return head
        if temp.prev is None:
            head=temp.next
        else:
            temp.prev.next=temp.next
        if temp.next is not None:
            temp.next.prev=temp.prev
        temp.prev=None
        temp.next=None
        return head

if __name__=="__main__":
    sol=Solution()
    head = Node(1)
    head.next=Node(2)
    head.next.next=Node(3)
    head.next.prev=head
    head.next.next.prev=head.next
    k=2
    new_head=sol.delete_kth_node(head, k)
    temp=head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()