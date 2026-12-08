class TreeNode:
    def __init__(self, data):
        self.data=data
        self.right=None
        self.left=None
class Solution:
    def is_symmetric(self, root):
        if root is None:
            return True
        def is_mirror(left, right):
            if left is None and right is None:
                return True
            if left is None or right is None:
                return False
            if right.data!=left.data:
                return False
            return (is_mirror(left.left, right.right) and is_mirror(left.right, right.left))
        return is_mirror(root.left, root.right)

if __name__=="__main__":
    sol=Solution()
    root=TreeNode(1)
    root.left=TreeNode(2)
    root.right=TreeNode(2)
    root.left.left=TreeNode(3)
    root.left.right=TreeNode(4)
    root.right.left=TreeNode(4)
    root.right.right=TreeNode(3)
    print(sol.is_symmetric(root))