class TreeNode:
    def __init__(self, data):
        self.data=data
        self.right=None
        self.left=None
class Solution:
    def max_depth(self, root):
        if root is None:
            return 0
        left=self.max_depth(root.left)
        right=self.max_depth(root.right)
        return 1+max(left, right)

if __name__=="__main__":
    sol=Solution()
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.left.left.left = TreeNode(6)
    print(sol.max_depth(root))