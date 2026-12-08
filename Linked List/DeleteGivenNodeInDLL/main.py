class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
        self.prev=None
class Solution:
    def delete_given_node(self, head, val):
        if head is None:
            return None
        temp=head
        while temp is not None:
            if temp.data==val:
                if temp.prev is None:
                    head=temp.next
                    if head is not None:
                        head.prev=None
                else:
                    temp.prev.next=temp.next
                    if temp.next is not None:
                        temp.next.prev=temp.prev
                break
            temp=temp.next
        return head

if __name__=="__main__":
    sol=Solution()
    head=Node(1)
    head.next=Node(2)
    head.next.next=Node(3)
    head.next.next.next=Node(4)
    head.next.next.next.next=Node(5)
    new_head=sol.delete_given_node(head, 3)
    temp=new_head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()