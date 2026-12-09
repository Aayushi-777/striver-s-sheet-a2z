class TreeNode:
    def __init__(self, data):
        self.data=data
        self.left=None
        self.right=None
class Solution:
    def has_two_sum(self, root, k):
        seen=set()
        def inorder(node):
            if node is None:
                return False
            if inorder(node.left):
                return True
            diff=k-node.data
            if diff in seen:
                return True
            seen.add(node.data)
            return inorder(node.right)
        return inorder(root)

if __name__=="__main__":
    sol=Solution()
    root = TreeNode(5)
    root.left = TreeNode(3)
    root.right = TreeNode(6)
    root.left.left = TreeNode(2)
    root.left.right = TreeNode(4)
    root.right.right = TreeNode(7)
    k=9
    print(sol.has_two_sum(root, k))