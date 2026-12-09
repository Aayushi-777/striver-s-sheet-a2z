class TreeNode:
    def __init__(self, data):
        self.data=data
        self.right=None
        self.left=None
class BSTIterator:
    def __init__(self, root):
        self.stack=[]
        self.pushAll(root)
    def pushAll(self, node):
        while node:
            self.stack.append(node)
            node=node.left
    def next(self):
        node=self.stack.pop()
        data=node.data
        if node.right:
            self.pushAll(node.right)
        return data
    def hasNext(self):
        return len(self.stack)>0

if __name__=="__main__":
    root = TreeNode(7)
    root.left = TreeNode(3)
    root.right = TreeNode(15)
    root.right.left = TreeNode(9)
    root.right.right = TreeNode(20)
    obj=BSTIterator(root)
    print(obj.next())
    print(obj.next())
    print(obj.hasNext())
    print(obj.next())
    print(obj.hasNext())
    print(obj.next())
    print(obj.hasNext())
    print(obj.next())
    print(obj.hasNext())