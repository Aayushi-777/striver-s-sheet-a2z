from collections import deque
class TreeNode:
    def __init__(self, data):
        self.data=data
        self.left=None
        self.right=None
class Solution:
    def build_tree(self, inorder, postorder):
        mp={}
        for i in range(len(inorder)):
            mp[inorder[i]]=i
        post_idx=len(postorder)-1
        def solve(start, end):
            nonlocal post_idx
            if start>end:
                return None
            root_val=postorder[post_idx]
            post_idx-=1
            root=TreeNode(root_val)
            pos=mp[root_val]
            root.right=solve(pos+1, end)
            root.left=solve(start, pos-1)
            return root
        return solve(0, len(inorder)-1)

def level_order(root):
    if root is None:
        return []
    ans=[]
    q=deque([root])
    while q:
        node=q.popleft()
        ans.append(node.data)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return ans

if __name__=="__main__":
    sol=Solution()
    postorder = [9, 15, 7, 20, 3]
    inorder = [9, 3, 15, 20, 7]
    root=sol.build_tree(inorder, postorder)
    print(level_order(root))