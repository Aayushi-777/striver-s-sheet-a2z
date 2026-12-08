class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
        self.prev=None
class Solution:
    def insert_node_before_kth(self, head, x, k):
        new_node=Node(x)
        if head is None:
            return new_node
        if k==1:
            new_node.next=head
            if head is not None:
                head.prev=new_node
            return new_node
        temp=head
        count=1
        while temp is not None and count<k:
            temp=temp.next
            count+=1
        if temp is None:
            return head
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
    x=7
    k=2
    new_head=sol.insert_node_before_kth(head, x, k)
    temp=new_head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()