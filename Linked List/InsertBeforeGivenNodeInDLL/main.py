class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
        self.prev=None
class Solution:
    def insert_before_given_node(self, node, x):
        new_node=Node(x)
        new_node.prev=node.prev
        new_node.next=node
        node.prev.next=new_node
        node.prev=new_node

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
    sol.insert_before_given_node(third, 7)
    temp=head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()
