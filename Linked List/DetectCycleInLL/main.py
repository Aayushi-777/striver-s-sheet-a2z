class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
class Solution:
    def detect_loop(self, head):
        slow=head
        fast=head
        while fast is not None and fast.next is not None:
            slow=slow.next
            fast=fast.next.next
            if slow==fast:
                return True
        return False

if __name__=="__main__":
    sol=Solution()
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)
    head.next.next.next.next.next = head.next
    print(sol.detect_loop(head))