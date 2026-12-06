class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
class Solution:
    def delete_kth_node(self, head, k):
        if k==1:
            return head.next
        temp=head
        count=1
        while temp is not None and count<k-1:
            temp=temp.next
            count+=1
        if temp is not None and temp.next is not None:
            temp.next=temp.next.next
        return head

if __name__=="__main__":
    sol=Solution()
    head = Node(3)
    head.next = Node(4)
    head.next.next = Node(5)
    k=2
    head=sol.delete_kth_node(head, k)
    temp=head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next