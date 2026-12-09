class TreeNode:
    def __init__(self, data):
        self.data=data
        self.right=None
        self.left=None
class Solution:
    def lca_bt(self, root, p, q):
        if root is None:
            return None
        if root==p or root==q:
            return root
        left=self.lca_bt(root.left, p, q)
        right=self.lca_bt(root.right, p, q)
        if left and right:
            return root
        if left:
            return left
        return right

if __name__=="__main__":
    sol=Solution()
    root=TreeNode(3)
    root.left=TreeNode(5)
    root.left.left=TreeNode(6)
    root.left.right=TreeNode(2)
    root.left.right.left=TreeNode(7)
    root.left.right.right=TreeNode(5)
    root.right=TreeNode(1)
    root.right.left=TreeNode(0)
    root.right.right=TreeNode(0)
    ans=sol.lca_bt(root, root.left, root.right)
    print(ans.data)