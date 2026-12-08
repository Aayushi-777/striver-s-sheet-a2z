class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
        self.prev=None
class Solution:
    def insert_node_before_tail(self, head, k):
        new_node=Node(k)
        if head is None:
            return new_node
        if head.next is None:
            new_node.next=head
            head.prev=new_node
            return new_node
        temp=head
        while temp.next is not None:
            temp=temp.next
        new_node.prev=temp.prev
        new_node.next=temp
        temp.prev.next=new_node
        temp.prev=new_node
        return head

if __name__=="__main__":
    sol=Solution()
    head=Node(1)
    second=Node(2)
    third=Node(3)
    fourth=Node(4)
    fifth=Node(5)
    head.next=second
    second.prev=head
    second.next=third
    third.next=fourth
    third.prev=second
    fourth.next=fifth
    fourth.prev=third
    fifth.prev=fourth
    new_head=sol.insert_node_before_tail(head, 6)
    temp=new_head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()