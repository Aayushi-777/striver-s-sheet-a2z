class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
        self.prev=None

class Solution:
    def construct_dll(self, arr):
        if len(arr)==0:
            return None
        head=Node(arr[0])
        temp=head
        for i in range(1, len(arr)):
            new_node=Node(arr[i])
            temp.next=new_node
            new_node.prev=temp
            temp=new_node
        return head

if __name__=="__main__":
    sol=Solution()
    arr=[1, 2, 3, 4]
    head=sol.construct_dll(arr)
    temp=head
    while temp is not None:
        print(temp.data, end=" ")
        temp=temp.next
    print()