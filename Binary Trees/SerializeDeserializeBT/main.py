from collections import deque
class TreeNode:
    def __init__(self, data):
        self.data=data
        self.right=None
        self.left=None
class Solution:
    def serialize(self, root):
        if root is None:
            return ""
        res=[]
        q=deque([root])
        while q:
            node=q.popleft()
            if node is None:
                res.append("#")
                continue
            res.append(str(node.data))
            q.append(node.left)
            q.append(node.right)
        while res and res[-1]=="#":
            res.pop()
        return ",".join(res)
    def deserialize(self, data):
        if not data:
            return None
        values=data.split(",")
        root=TreeNode(int(values[0]))
        q=deque([root])
        i=1
        while q and i<len(values):
            node=q.popleft()
            if values[i]!="#":
                node.left=TreeNode(int(values[i]))
                q.append(node.left)
            i+=1
            if i<len(values) and values[i]!="#":
                node.right=TreeNode(int(values[i]))
                q.append(node.right)
            i+=1
        return root

def inorder(root):
    if root is None:
        return None
    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)

if __name__=="__main__":
    sol=Solution()
    root = TreeNode(7)
    root.left = TreeNode(3)
    root.right = TreeNode(15)
    root.right.left = TreeNode(9)
    root.right.right = TreeNode(20)    
    serialized=sol.serialize(root)
    print(serialized)
    new_root=sol.deserialize(serialized)
    inorder(new_root)

        
