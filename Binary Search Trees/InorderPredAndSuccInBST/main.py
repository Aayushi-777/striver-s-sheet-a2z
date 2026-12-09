class TreeNode:
    def __init__(self, data):
        self.data=data
        self.left=None
        self.right=None
class Solution:
    def pred_succ_bst(self, root, key):
        pred=-1
        succ=-1
        curr=root
        while curr:
            if curr.data<key:
                pred=curr.data
                curr=curr.right
            else:
                curr=curr.left
        curr=root
        while curr:
            if curr.data>key:
                succ=curr.data
                curr=curr.left
            else:
                curr=curr.right
        return [pred, succ]

if __name__=="__main__":
    sol=Solution()
    root = TreeNode(5)
    root.left = TreeNode(2)
    root.right = TreeNode(10)
    root.left.left = TreeNode(1)
    root.left.right = TreeNode(4)
    root.right.left = TreeNode(7)
    root.right.right = TreeNode(12)
    key=10
    ans=sol.pred_succ_bst(root, key)
    print(ans)
