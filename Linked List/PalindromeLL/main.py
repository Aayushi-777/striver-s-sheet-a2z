class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
class Solution:
    def is_palindrome(self, head):
        if head is None or head.next is None:
            return True
        slow=head
        fast=head
        while fast.next is not None and fast.next.next is not None:
            slow=slow.next
            fast=fast.next.next
        prev=None
        curr=slow.next
        while curr is not None:
            nextNode=curr.next
            curr.next=prev
            prev=curr
            curr=nextNode
        first=head
        second=prev
        while second is not None:
            if first.data!=second.data:
                return False
            first=first.next
            second=second.next
        return True

if __name__=="__main__":
    sol=Solution()
    head = Node(3)
    head.next = Node(7)
    head.next.next = Node(5)
    head.next.next.next = Node(7)
    head.next.next.next.next = Node(3)
    print(sol.is_palindrome(head))