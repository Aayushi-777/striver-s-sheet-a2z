class TreeNode:
    def __init__(self, data):
        self.data=data
        self.left=None
        self.right=None
class Solution:
    def morris_inorder(self, root):
        ans=[]
        curr=root
        while curr:
            if curr.left is None:
                ans.append(curr.data)
                curr=curr.right
            else:
                prev=curr.left
                while prev.right and prev.right!=curr:
                    prev=prev.right
                if prev.right is None:
                    prev.right=curr
                    curr=curr.left
                else:
                    prev.right=None
                    ans.append(curr.data)
                    curr=curr.right
        return ans

if __name__=="__main__":
    sol=Solution()
    root = TreeNode(1)
    root.left = TreeNode(4)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(2)
    res=sol.morris_inorder(root)
    print(res)