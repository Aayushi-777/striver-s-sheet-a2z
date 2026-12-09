class TreeNode:
    def __init__(self, data):
        self.data=data
        self.right=None
        self.left=None
class Solution:
    def lca_bst(self, root, p, q):
        if root is None:
            return None
        if p<root.data and q<root.data:
            return self.lca_bst(root.left, p, q)
        if p>root.data and q>root.data:
            return self.lca_bst(root.right, p, q)
        return root

if __name__=="__main__":
    sol=Solution()
    root = TreeNode(5)
    root.left = TreeNode(3)
    root.right = TreeNode(6)
    root.left.left = TreeNode(2)
    root.left.right = TreeNode(4)
    root.right.right = TreeNode(7)
    p=2
    q=4
    ans=sol.lca_bst(root, p, q)
    print(ans.data)