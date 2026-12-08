class TreeNode:
    def __init__(self, data):
        self.data=data
        self.right=None
        self.left=None
class Solution:
    def is_children_sum(self, root):
        if root is None:
            return True
        if root.left is None and root.right is None:
            return True
        left_data=root.left.data if root.left else 0
        right_data=root.right.data if root.right else 0
        if root.data!=left_data+right_data:
            return False
        return (self.is_children_sum(root.right) and self.is_children_sum(root.left))

if __name__=="__main__":
    sol=Solution()
    root=TreeNode(10)
    root.left=TreeNode(4)
    root.right=TreeNode(6)
    root.left.left=TreeNode(1)
    root.left.right=TreeNode(3)
    root.right.left=TreeNode(2)
    root.right.right=TreeNode(4)
    print(sol.is_children_sum(root))