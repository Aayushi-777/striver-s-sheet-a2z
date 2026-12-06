class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
class Solution:
    def insert_before_value_x(self, head, X, val):
        if head is not None and head.data==X:
            new_node=Node(val)
            new_node.next=head
            return new_node
        temp=head
        while temp is not None and temp.next is not None:
            if temp.next.data==X:
                new_node=Node(val)
                new_node.next=temp.next
                temp.next=new_node
                return head
            temp=temp.next
        return head

if __name__=="__main__":
    sol=Solution()
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    X=2
    val=5
    head=sol.insert_before_value_x(head, X, val)
    temp=head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()