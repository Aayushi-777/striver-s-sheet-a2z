class Node:
    def __init__(self, data):
        self.data=data
        self.next=None

class Solution:
    def starting_of_loop(self, head):
        slow=head
        fast=head
        while fast is not None and fast.next is not None:
            slow=slow.next
            fast=fast.next.next
            if slow==fast:
                slow=head
                while slow!=fast:
                    slow=slow.next
                    fast=fast.next
                return slow.data
        return -1

if __name__=="__main__":
    sol=Solution()
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)
    head.next.next.next.next.next = head.next
    print(sol.starting_of_loop(head))