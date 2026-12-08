class TreeNode:
    def __init__(self, val):
        self.val=val
        self.left=None
        self.right=None
class Solution:
    def search_bst(self, root, val):
        while root is not None:
            if root.val==val:
                return root
            elif val<root.val:
                root=root.left
            else:
                root=root.right
        return None

if __name__=="__main__":
    sol=Solution()
    root = TreeNode(4)
    root.left = TreeNode(2)
    root.right = TreeNode(7)
    root.left.left = TreeNode(1)
    root.left.right = TreeNode(3)
    val=2
    res=sol.search_bst(root, val)
    def print_tree(root):
        if root is None:
            print([])
            return
        queue=[root]
        ans=[]
        while queue:
            node=queue.pop(0)
            ans.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        print(ans)
    print_tree(root)
    print(res.val)